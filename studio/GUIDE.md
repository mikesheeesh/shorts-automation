# How to make the next videos

The channel is English psychology Shorts, narrated by the same voice (`am_michael`, speed about 1.12).
Finished videos go to `queue/NNN-name/{video.mp4,meta.json}`; `publish.yml` uploads the lowest number
every day and deletes it from the queue. What went out is in `content/published.json`.

## Tools (run from `studio/`, after `bash setup.sh && . v/bin/activate`)
1. Add the script to the `V` dict in `say.py`, as (sentence, pause after it), then `python say.py NAME`.
   It writes `NAME/vo.wav` and `NAME/t.json` with the time of every word. Fix any `missing` or `ALIGN` line.
2. Write `NAME.py` like `airport.py`, `stamps.py`, `count.py`, `gray.py` or `franklin.py`: `from kit import *`,
   `F=Film('NAME')`, one function per shot `(c,t,u,d)`, then `F.S`, `MUS`, `SFX`. Time shots with `F.w(line,'word',nth)`
   and `F.L(line)`; `w` matches word beginnings, so 'the' also finds 'they'.
3. `python NAME.py sheet` draws one frame per shot to `NAME/sheet.jpg`. LOOK at it and fix it before rendering.
4. `python mixlib.py NAME`, then `bash render.sh NAME` gives `NAME/NAME.mp4`. Pull 6 frames from it and look again.

## What a video must be
- 25-38 seconds, 1080x1920, a new shot about every 2 seconds, drawn for the exact words being said.
- The first second shows the strangest image of the story. The last frame leads back to the first.
- Its own story shape, look, palette and music. Never reuse the outline or look of another recent video. Never open with
  "It's called the ... effect". Mix formats: true story, experiment, viewer test, illusion, object as a character.
- Picture between y=150 and y=1250, captions at about y=1420, nothing important below 1500 or cut off at the sides.
- Every claim checked against real sources on the web. If a story is only an anecdote, the narration says so.
  Name the study in the description. Skip a topic that cannot be confirmed.
- No medical, political, sexual, self-harm or violent topics, no real living people, no known characters, logos or songs.

## Topics already used (also check `content/scripts_pool.json`, `content/published.json` and `queue/`)
decoy effect, occupied waiting time, inattentional blindness, same-color illusion, Ben Franklin effect, endowed progress, anticipation in football (Ronaldo in the dark, Messi walking),
Clever Hans the counting horse (`hans.py`: chalk drawings on a blackboard, waltz music),
the invisible scar experiment (`scar.py`: two-ink navy and coral poster print with halftone dots, finger-snap jazz),
the waterfall illusion / motion aftereffect (`falls.py`: cut-paper diorama with soft shadows, viewer test with a frozen picture, harp in six-eight),
the London Tube strike of 2014 and keeping a habit unchecked (`strike.py`: transit-map diagram with a yellow dot as the hero, night-train electronica),
the 17,000 lost wallets and honesty (`wallet.py`: pixel-art video game narrated by the wallet itself, chiptune)

## Football videos
`duo.py` has the channel's own cartoon footballers: Blaze (red curls, orange kit, always running) and Sage (locs in a bun,
teal glasses, purple kit, calm). Use them for true football stories. The narration may name real players when the facts are
checked, but nobody on screen may resemble a real player, and no club badges or match footage. `duo.py` uses the voice files of `football`.
