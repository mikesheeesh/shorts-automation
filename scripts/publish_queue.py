"""Uploads the oldest video in queue/ to YouTube, then takes it out of the queue.

  python scripts/publish_queue.py           # upload the next video
  python scripts/publish_queue.py --check   # test the YouTube sign-in and the queue, upload nothing

Each queue item is a folder, uploaded in name order: queue/NNN-name/{video.mp4,meta.json}
"""
import argparse
import datetime
import json
import os
import shutil
import sys

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ROOT
from upload_youtube import SCOPES, TOKEN_PATH, get_authenticated_service, upload_short

QUEUE = os.path.join(ROOT, "queue")
DONE = os.path.join(ROOT, "content", "published.json")


def load_done():
    if not os.path.exists(DONE):
        return []
    with open(DONE, encoding="utf-8") as f:
        return json.load(f)


def pending(done):
    ids = {d["id"] for d in done}
    out = []
    for name in sorted(os.listdir(QUEUE)) if os.path.isdir(QUEUE) else []:
        video = os.path.join(QUEUE, name, "video.mp4")
        meta = os.path.join(QUEUE, name, "meta.json")
        if name not in ids and os.path.exists(video) and os.path.exists(meta):
            with open(meta, encoding="utf-8") as f:
                out.append((name, video, json.load(f)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    done = load_done()
    items = pending(done)
    print(f"Videos in queue: {len(items)}")

    if args.check:
        Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES).refresh(Request())
        print("YouTube sign-in: OK")
        print("Next:", items[0][2]["title"] if items else "nothing")
        return

    if not items:
        sys.exit("The queue is empty: nothing was uploaded. Ask Claude for new videos.")

    name, video, meta = items[0]
    res = upload_short(get_authenticated_service(), video, meta["title"], meta["description"],
                       meta["tags"], category_id="27", privacy_status="public")
    url = f"https://youtube.com/shorts/{res['id']}"
    print("Uploaded:", url, res.get("status", {}).get("privacyStatus"))
    done.append({"id": name, "title": meta["title"], "url": url,
                 "date": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")})
    with open(DONE, "w", encoding="utf-8") as f:
        json.dump(done, f, ensure_ascii=False, indent=2)
    shutil.rmtree(os.path.join(QUEUE, name))


if __name__ == "__main__":
    main()
