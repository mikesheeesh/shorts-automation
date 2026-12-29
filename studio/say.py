import numpy as np, soundfile as sf, json, re, sys, os
from kokoro_onnx import Kokoro
from scipy.signal import resample_poly
from pocketsphinx import Decoder
SR=24000
V=dict(
airport=('am_michael',1.12,[("There's a famous story about an airport. Passengers hated waiting for their bags.",.15),("So they hired more staff. The wait dropped to eight minutes.",.12),("The complaints kept coming.",.3),("Then someone noticed something odd. Walking to the carousel took one minute. Standing there took seven.",.2),("So they didn't speed up the bags. They moved the gates further away.",.2),("Now passengers walked six times longer. And the bags were already there.",.22),("Same wait. Complaints? Almost zero.",.3),("Because your brain doesn't count minutes. It counts empty ones.",.2),("That's why you'll find mirrors next to elevators.",.6)]),
stamps=('am_michael',1.12,[("Which of these cards would you actually finish?",.2),("This one needs eight stamps. This one needs ten, but two are already done.",.2),("Look closely. It's the same deal. Eight to go, either way.",.2),("A car wash handed out three hundred of them.",.15),("Card one: nineteen percent came back for the free wash. Card two: thirty-four.",.25),("Nearly double, for two stamps that cost nothing.",.25),("Nobody likes starting from zero. But quitting halfway? That hurts.",.25),("So give your next goal a head start. Write down two things you already did.",.6)]),
count=('am_michael',1.12,[("Count the bounces. Only the yellow ball. Ready? Go.",8.6),("If you said eleven, nice work.",.25),("But did you see the penguin?",.7),("Or the wall changing color? Or the plant that became a cactus?",.35),("Go back and check. It was all there.",.3),("In the famous version of this test, about half the people missed a gorilla.",.25),("Your eyes saw it. Your brain threw it away, because you gave it a job.",.6)]),
gray=('am_michael',1.1,[("These two squares are the exact same color.",.35),("No, really. Watch.",.25),("I'll connect them.",1.0),("Same gray. Take it away, and they split again.",.4),("Your eyes measured the light just fine. Then your brain corrected it.",.2),("It sees a shadow, and decides: that square must be lighter than it looks.",.3),("Now you know the trick. And it still works.",.4),("So, what else is your brain quietly fixing?",.6)]),
franklin=('am_michael',1.12,[("Benjamin Franklin had a rival who couldn't stand him.",.2),("He didn't argue. He didn't flatter him. He asked for a favor.",.25),("The man owned a very rare book. Franklin asked to borrow it.",.2),("It arrived right away. A week later, he sent it back with a thank you note.",.2),("The next time they met, the rival spoke to him, kindly, for the first time. They stayed friends for life.",.3),("Why? You don't do favors for people you hate. So your brain edits the story: I must like this guy.",.25),("Want someone on your side? Don't do them a favor. Ask for a small one.",.6)]),
football=('am_michael',1.12,[("They turned off the lights. Ronaldo still scored.",.3),("It was a filmed test, back in twenty eleven. A player crosses the ball. Then, total darkness.",.3),("He couldn't see it land. So his brain finished the flight without him.",.2),("The clue came before the kick: the other player's hips and legs.",.3),("Now look at Messi. At the twenty twenty-six World Cup, almost half the distance he covered was walking.",.2),("The most of any outfield player. But he isn't resting. He's reading.",.25),("Where's the defender? Where's the gap? Where will it be next?",.3),("One runs. One walks. Same trick: they play a few seconds ahead.",.3),("Your eyes show you now. Great players see next.",.7)]),
hans=('am_michael',1.12,[("This horse could do math.",.25),("Ask him two plus three, and he'd tap his hoof. Five times.",1.95),("Berlin, nineteen oh four. Thirteen experts came to find the trick. They found nothing.",.2),("Then a scientist held up number cards, without looking at them himself. Hans went from ninety-eight percent right, to eight.",.3),("He wasn't counting. He was watching you.",.25),("At the right tap, your head moves up. About one millimeter. You never notice.",.25),("So the scientist played the horse. Twenty-five people thought of a number. All but two gave the same tiny signal.",.3),("Go on. Pick a number. He's watching.",.8)]),
moon=('am_fenrir',1.0,[("Tonight, the Moon disappears.",.9),("First, you'd notice the dark. Then the stars. More than you've ever seen.",.35),("Next, the ocean relaxes. The Moon drives most of the tides. Without it, they shrink to about a third.",.35),("Nothing falls. Nothing explodes. The real damage is slow.",.4),("The Moon keeps the Earth's tilt steady. Without it, that tilt starts to wander.",.25),("An early study said up to eighty-five degrees. Newer ones say less.",.35),("At the extreme, the poles would bake for months. And ice could creep across the equator.",.4),("And the Moon is already leaving. Almost four centimeters, every year.",.4),("So look up tonight.",1.0)]))
if __name__=='__main__':
    k=Kokoro('k.onnx','voices.bin')
    for name in sys.argv[1:] or V:
        voice,speed,LL=V[name]; t=.1; parts=[np.zeros(int(.1*SR),'f4')]; out=[]
        for i,(s,gap) in enumerate(LL):
            a,_=k.create(s,voice=voice,speed=speed,lang='en-us'); n=np.where(abs(a)>.012)[0]; a=a[max(0,n[0]-300):n[-1]+1500]; D=len(a)/SR
            words=s.split(); al=[re.sub(r"[^a-z']",' ',x.lower()).split() for x in words]; flat=[x for g in al for x in g]
            d=Decoder(samprate=16000,lm=None,loglevel='FATAL')
            for x in set(flat):
                if d.lookup_word(x) is None: print('missing',x); d.add_word(x,'AH',True)
            d.set_align_text(' '.join(flat)); p=np.concatenate([np.zeros(3200),resample_poly(a,2,3),np.zeros(6400)])
            d.start_utt(); d.process_raw((np.clip(p,-1,1)*32000).astype('<i2').tobytes(),full_utt=True); d.end_utt()
            seg=[(re.sub(r'\(\d+\)','',g.word),g.start_frame/100-.2,(g.end_frame+1)/100-.2) for g in (d.seg() or []) if not re.match(r'[<\[]',g.word)]
            if len(seg)==len(flat)-1 and [q[0] for q in seg]==flat[:-1]: e=seg[-1][2]-.12; seg[-1]=(seg[-1][0],seg[-1][1],e); seg.append((flat[-1],e,D))
            if len(seg)!=len(flat):
                print('ALIGN',name,i,len(seg),len(flat)); tot=sum(len(x)+1 for x in flat); c=0; seg=[]
                for x in flat: seg.append((x,D*c/tot,D*(c+len(x))/tot)); c+=len(x)+1
            j=0; W=[]
            for x,g in zip(words,al): q=seg[j:j+len(g)]; j+=len(g); W.append([x,round(t+max(0,q[0][1]),3),round(t+min(D,q[-1][2]),3)])
            out.append(dict(start=t,end=t+D,words=W)); parts+=[a,np.zeros(int(gap*SR),'f4')]; t+=D+int(gap*SR)/SR
        os.makedirs(name,exist_ok=True); sf.write(f'{name}/vo.wav',np.concatenate(parts),SR); json.dump(dict(lines=out,dur=t),open(f'{name}/t.json','w')); print(name,round(t,2),[round(o['start'],1) for o in out])
