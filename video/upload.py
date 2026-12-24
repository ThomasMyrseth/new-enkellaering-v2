"""Uploads finished videos to YouTube, one playlist per subject, and links them from Pensumhjelp.

Run from video/ (one-time setup: README, «Publish on YouTube»):

    uv run python upload.py                     # dry run: what would be uploaded, with titles and descriptions
    uv run python upload.py --upload            # upload as private videos, to check in YouTube Studio
    uv run python upload.py --publish           # make them public and add the «Se video» links to the KB
    uv run python upload.py --publish Kjerneregelen ...   # only these scenes (works with every mode)

Only scenes with a final render are uploaded (./render.sh <scene> <Class> final). youtube.json records
every upload, so a rerun never uploads a video twice and picks up where a failed run stopped.
"""

import argparse
import ast
import json
import os
import re
import subprocess
import sys
import time
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import catalog
from enkel.chapters import stamp, youtube_problems
from pensum.infrastructure.file_knowledge_base import KnowledgeBaseError, parse_topic  # on sys.path via catalog

VIDEO = catalog.VIDEO
REPO = catalog.REPO
KB = REPO / "server" / "knowledge_base"
STATE = VIDEO / "youtube.json"
SECRET = VIDEO / "youtube_client_secret.json"
TOKEN = VIDEO / "youtube_token.json"
SCOPES = ["https://www.googleapis.com/auth/youtube"]  # upload, playlists and privacy changes
SITE = "https://www.enkellaering.no/pensum"
FPS = 60  # render.sh final renders 1080p60
EDUCATION = "27"  # YouTube category id
QUOTA_ERRORS = ("quotaExceeded", "uploadLimitExceeded")
NOT_IN_TITLE = set("\\{}<>$")  # LaTeX left in a rule name, and what YouTube rejects in titles and tags


@dataclass
class Video:
    scene: Path
    cls: str | None
    exam: str | None  # «Eksamen 1T vår 2023 (MAT1021, LK20), del 1, oppgave 2», from the scene docstring
    title: str
    subject_id: str
    subject_name: str
    rule_id: str
    label: str
    topic_file: Path
    topic_url: str
    video_url: str | None = None  # already linked in the KB

    @property
    def key(self) -> str:
        return self.scene.relative_to(VIDEO).as_posix()

    @property
    def mp4(self) -> Path:
        return VIDEO / "media" / "videos" / self.scene.stem / f"1080p{FPS}" / f"{self.cls}.mp4"

    @property
    def chapters_file(self) -> Path:
        return VIDEO / "media" / "chapters" / f"{self.cls}-{FPS}fps.json"


def scene_info(path: Path) -> tuple[str | None, str | None, str | None]:
    """The scene class, the exam it credits and an optional TITLE override, read without running manim."""
    tree = ast.parse(path.read_text())
    classes = [
        n.name
        for n in tree.body
        if isinstance(n, ast.ClassDef) and any(getattr(b, "id", None) == "VoiceoverScene" for b in n.bases)
    ]
    doc = " ".join((ast.get_docstring(tree) or "").split())
    exam = re.search(r"Exam task: (Eksamen .+?), Utdanningsdirektoratet", doc)
    title = next(
        (
            n.value.value
            for n in tree.body
            if isinstance(n, ast.Assign)
            and [getattr(t, "id", None) for t in n.targets] == ["TITLE"]
            and isinstance(n.value, ast.Constant)
            and isinstance(n.value.value, str)
        ),
        None,
    )
    return (classes[0] if len(classes) == 1 else None), (exam.group(1) if exam else None), title


def short_subject(subject_name: str) -> str:
    return subject_name.removeprefix("Matematikk ")


def default_title(label: str, subject_name: str) -> str:
    # lower-case the first letter of «Cosinussetningen», not of an acronym like «ABC»
    if label[1:2].islower():
        label = label[0].lower() + label[1:]
    return f"Hva er {label}? | {short_subject(subject_name)} matematikk"


def load_videos() -> list[Video]:
    videos = []
    for s in catalog.FileKnowledgeBase(KB).subjects():
        for c in s.chapters:
            for t in c.topics:
                for r in t.rules:
                    scene = catalog.scene_path(s.id, t.id, r.id)
                    if not scene.exists():
                        continue
                    cls, exam, title = scene_info(scene)
                    label = r.label_md.replace("$", "")
                    videos.append(
                        Video(
                            scene=scene,
                            cls=cls,
                            exam=exam,
                            title=title or default_title(label, s.name),
                            subject_id=s.id,
                            subject_name=s.name,
                            rule_id=r.id,
                            label=label,
                            topic_file=KB / s.id / c.id / f"{t.id}.md",
                            topic_url=f"{SITE}/{s.id}/{c.id}/{t.id}",
                            video_url=r.video_url,
                        )
                    )
    return videos


def description(v: Video, chapters: list[tuple[str, float]]) -> str:
    text = "\n".join(
        [
            f"{v.title.split(' | ')[0]} En gjennomgang for {v.subject_name}, med eksempler, vanlige feil "
            "og en ekte eksamensoppgave løst steg for steg.",
            "",
            *(f"{stamp(s)} {t}" for t, s in chapters),
            "",
            f"Øv mer på Pensumhjelp: {v.topic_url}",
            "",
            f"Eksamensoppgaven er fra {v.exam}, Utdanningsdirektoratet.",
            "Stemmen i videoen er AI-generert.",
        ]
    )
    return text.replace("<", "‹").replace(">", "›")  # YouTube rejects < and > in descriptions


def problems(v: Video, all_videos: list[Video], state: dict) -> list[str]:
    """Why this video can't be uploaded yet; empty when it can."""
    if v.cls is None:
        return ["the scene file needs exactly one VoiceoverScene class"]
    p = []
    if not v.exam:
        p.append("no «Exam task: Eksamen …, Utdanningsdirektoratet» line in the scene docstring")
    clashes = [o.key for o in all_videos if o is not v and (o.cls == v.cls or o.scene.stem == v.scene.stem)]
    if clashes:
        p.append(f"shares its class or file name with {', '.join(clashes)}, so their renders overwrite each other")
    if v.video_url:
        p.append(f"the KB already links this rule to {v.video_url}")
    for key, rec in state["videos"].items():
        if key != v.key and rec["status"] != "deleted" and (rec["subject"], rec["rule"]) == (v.subject_id, v.rule_id):
            p.append(f"youtube.json already has a video of this rule, from {key} (was the scene renamed?)")
    if NOT_IN_TITLE & set(v.title) or len(v.title) > 100:
        p.append(f"the title has LaTeX, < or >, or is over 100 characters: set TITLE in the scene ({v.title!r})")
    render = f"./render.sh {v.key} {v.cls} final"
    if not v.mp4.exists() or not v.chapters_file.exists():
        return p + [f"no final render: {render}"]
    if not v.chapters_file.with_suffix(".final").exists():
        p.append(f"the agenda times of the last 60 fps render were not final: {render}")
    # the chapters file is written while the scene renders, just before its mp4
    inputs = [v.scene, v.chapters_file, *(VIDEO / "enkel").glob("*.py")]
    if v.mp4.stat().st_mtime < max(f.stat().st_mtime for f in inputs):
        p.append(f"the final render is older than the scene, its chapter times or enkel/: {render}")
    p += [f"YouTube chapters: {x}" for x in youtube_problems(load_chapters(v))]
    return p


def load_chapters(v: Video) -> list[tuple[str, float]]:
    return list(json.loads(v.chapters_file.read_text()).items())


def add_link(text: str, rule_id: str, url: str) -> str:
    """Adds `video-<rule-id>: <url>` to a topic file's frontmatter; the KB parser turns it into «Se video»."""
    end = text.find("\n---\n", 4)
    if not text.startswith("---\n") or end == -1:
        raise ValueError("the topic file has no frontmatter")
    key = f"video-{rule_id}"
    for line in text[4:end].splitlines():
        k, _, value = line.partition(":")
        if k.strip() == key:
            if value.strip() == url:
                return text
            raise ValueError(f"{key} already links to {value.strip()}")
    return f"{text[:end]}\n{key}: {url}{text[end:]}"


def write_atomic(path: Path, text: str) -> None:
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text)
    os.replace(tmp, path)


def load_state() -> dict:
    return json.loads(STATE.read_text()) if STATE.exists() else {"playlists": {}, "videos": {}}


def save_state(state: dict) -> None:
    write_atomic(STATE, json.dumps(state, ensure_ascii=False, indent=2) + "\n")


def video_status(privacy: str) -> dict:
    # videos.update replaces the whole status part, so always send every field
    return {
        "privacyStatus": privacy,
        "selfDeclaredMadeForKids": False,
        "containsSyntheticMedia": False,  # YouTube's flag is for realistic fakes of people and events, not a narrator
        "embeddable": True,
        "license": "youtube",
        "publicStatsViewable": True,
    }


def youtube():
    from google.auth.exceptions import RefreshError
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build

    creds = Credentials.from_authorized_user_file(str(TOKEN), SCOPES) if TOKEN.exists() else None
    if creds and not creds.valid and creds.refresh_token:
        try:
            creds.refresh(Request())
        except RefreshError:  # an OAuth app in testing mode gets refresh tokens that expire after 7 days
            creds = None
    if not creds or not creds.valid:
        if not SECRET.exists():
            sys.exit(f"Missing {SECRET.name}: see README, «Publish on YouTube».")
        creds = InstalledAppFlow.from_client_secrets_file(str(SECRET), SCOPES).run_local_server(port=0)
    with os.fdopen(os.open(TOKEN, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as f:
        f.write(creds.to_json())
    return build("youtube", "v3", credentials=creds)


def check_channel(yt, state: dict) -> None:
    """Stops unless the signed-in channel is the one youtube.json uploads to; the first run records it."""
    items = yt.channels().list(part="id,snippet", mine=True).execute(num_retries=3).get("items", [])
    if not items:
        sys.exit("This Google account has no YouTube channel. Delete youtube_token.json and sign in with the channel's account.")
    channel = {"id": items[0]["id"], "title": items[0]["snippet"]["title"]}
    if "channel" not in state:
        state["channel"] = channel
        save_state(state)
        sys.exit(
            f"Signed in to the channel «{channel['title']}» ({channel['id']}) and saved it in youtube.json.\n"
            "If that's the right channel, run the same command again. If not, delete youtube_token.json and the "
            "channel entry in youtube.json, and sign in again."
        )
    if channel["id"] != state["channel"]["id"]:
        sys.exit(
            f"Signed in to «{channel['title']}», but youtube.json uploads to «{state['channel']['title']}». "
            "Delete youtube_token.json and sign in with the right account."
        )


def normalized(v: Video) -> Path:
    """The final render with its loudness raised to YouTube's -14 LUFS (the narration renders quiet)."""
    out = VIDEO / "media" / "upload" / f"{v.subject_id}-{v.scene.stem}.mp4"
    if not out.exists() or out.stat().st_mtime < v.mp4.stat().st_mtime:
        out.parent.mkdir(parents=True, exist_ok=True)
        part = out.with_suffix(".part.mp4")  # an interrupted ffmpeg run must never look finished
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-i", v.mp4, "-c:v", "copy",
             "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", part],
            check=True,
        )  # fmt: skip
        os.replace(part, out)
    return out


def tags(v: Video) -> list[str]:
    rule = [] if NOT_IN_TITLE & set(v.label) else [v.label]  # a rule name with LaTeX is no use as a tag
    return [*rule, f"{short_subject(v.subject_name)} matematikk", "matematikk", "eksamen", "Enkel Læring"]


def upload(yt, v: Video) -> str:
    import httplib2
    from googleapiclient.http import MediaFileUpload

    body = {
        "snippet": {
            "title": v.title,
            "description": description(v, load_chapters(v)),
            "tags": tags(v),
            "categoryId": EDUCATION,
            "defaultLanguage": "no",
            "defaultAudioLanguage": "no",
        },
        "status": video_status("private"),
    }
    media = MediaFileUpload(str(normalized(v)), mimetype="video/mp4", chunksize=16 * 1024 * 1024, resumable=True)
    request = yt.videos().insert(part="snippet,status", body=body, media_body=media)
    response, drops = None, 0
    while response is None:
        try:
            progress, response = request.next_chunk(num_retries=5)  # retries 5xx with backoff
        except (OSError, httplib2.HttpLib2Error):
            # a dropped connection: the next call asks YouTube how far the upload got and resumes, or gets the
            # finished video if it completed
            drops += 1
            if drops > 5:
                raise
            time.sleep(2**drops)
            continue
        if progress:
            print(f"  {int(progress.progress() * 100)} %", end="\r", flush=True)
    return response["id"]


def upload_one(yt, state: dict, v: Video) -> None:
    from googleapiclient.errors import HttpError

    rec = state["videos"][v.key] = {
        "class": v.cls,
        "subject": v.subject_id,
        "rule": v.rule_id,
        "topic_file": v.topic_file.relative_to(REPO).as_posix(),
        "status": "pending",  # until YouTube returns an id; a crash leaves it for a person to check in Studio
        "uploaded": date.today().isoformat(),
    }
    save_state(state)
    print(f"upload   {v.key}")
    try:
        rec["id"] = upload(yt, v)
    except HttpError:
        del state["videos"][v.key]  # YouTube answered with an error, so it made no video
        save_state(state)
        raise
    rec["status"] = "private"
    save_state(state)
    print(f"         https://youtu.be/{rec['id']}")


def playlist(yt, state: dict, rec: dict) -> str:
    if rec["subject"] not in state["playlists"]:
        name = next(s.name for s in catalog.FileKnowledgeBase(KB).subjects() if s.id == rec["subject"])
        made = yt.playlists().insert(
            part="snippet,status",
            body={
                "snippet": {
                    "title": name,
                    "description": f"Forklaringsvideoer i {name} fra Enkel Læring. Øv mer på {SITE}",
                    "defaultLanguage": "no",
                },
                # public from the start: viewers don't see the private videos in it
                "status": {"privacyStatus": "public"},
            },
        ).execute()
        state["playlists"][rec["subject"]] = made["id"]
        save_state(state)
    return state["playlists"][rec["subject"]]


def while_new(request, num_retries=0):
    """Runs a playlistItems request; a playlist made seconds ago answers 404 playlistNotFound for a short while."""
    from googleapiclient.errors import HttpError

    for wait in (2, 5, 10, 20, None):
        try:
            return request.execute(num_retries=num_retries)
        except HttpError as e:
            if wait is None or e.resp.status != 404:
                raise
            time.sleep(wait)


def link(rec: dict) -> None:
    """Writes the «Se video» link and checks the topic still parses; a KB that fails to parse breaks every pensum page."""
    topic = REPO / rec["topic_file"]
    old = topic.read_text()
    write_atomic(topic, add_link(old, rec["rule"], f"https://www.youtube.com/watch?v={rec['id']}"))
    try:
        parse_topic(topic)
    except KnowledgeBaseError as e:
        write_atomic(topic, old)
        sys.exit(f"Linking {rec['rule']} would break {rec['topic_file']}, so it was left as it was: {e}")


def finish(yt, state: dict, keys: set[str]) -> int:
    """Steps after the upload itself, each saved as soon as it's done: the playlist, then the KB link.

    Returns how many KB links it added."""
    linked = 0
    for key, rec in state["videos"].items():
        if key not in keys or rec["status"] in ("pending", "deleted"):
            continue
        if not rec.get("in_playlist"):
            pl = playlist(yt, state, rec)
            # check first: a rerun after a failed response must not add the video twice
            if not while_new(yt.playlistItems().list(part="id", playlistId=pl, videoId=rec["id"]), num_retries=3)["items"]:
                while_new(yt.playlistItems().insert(
                    part="snippet",
                    body={"snippet": {"playlistId": pl, "resourceId": {"kind": "youtube#video", "videoId": rec["id"]}}},
                ))
            rec["in_playlist"] = True
            save_state(state)
        if rec["status"] == "public" and not rec.get("linked"):
            items = yt.videos().list(part="status", id=rec["id"]).execute(num_retries=3)["items"]
            upload_status = items[0]["status"]["uploadStatus"] if items else "deleted"
            if upload_status != "processed":
                print(f"waiting  {key}: YouTube says «{upload_status}», not «processed»; run --publish again later")
                continue
            link(rec)
            rec["linked"] = True
            save_state(state)
            linked += 1
            print(f"linked   {key} in {rec['topic_file']}")
    return linked


def publish(yt, state: dict, keys: set[str]) -> None:
    from googleapiclient.errors import HttpError

    for key, rec in state["videos"].items():
        if key not in keys or rec["status"] != "private":
            continue
        try:
            yt.videos().update(part="status", body={"id": rec["id"], "status": video_status("public")}).execute()
        except HttpError as e:
            if e.resp.status != 404:
                raise
            rec["status"] = "deleted"  # removed in Studio after review; --upload may upload a new version
            save_state(state)
            print(f"deleted  {key}: no longer on YouTube, skipped")
            continue
        rec["status"] = "public"
        save_state(state)
        print(f"public   {key}")


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("only", nargs="*", metavar="SceneClass", help="only these scenes (default: all)")
    ap.add_argument("--upload", action="store_true", help="upload the ready videos as private (default: dry run)")
    ap.add_argument("--publish", action="store_true", help="make the private uploads public and link them")
    args = ap.parse_args(argv)

    videos = load_videos()
    unknown = set(args.only) - {v.cls for v in videos}
    if unknown:
        sys.exit(f"No scene class {', '.join(sorted(unknown))} for a KB rule.")
    state = load_state()
    picked = [v for v in videos if not args.only or v.cls in args.only]
    keys = {v.key for v in picked}
    todo = []
    for v in picked:
        rec = state["videos"].get(v.key)
        if rec and rec["status"] == "pending":
            print(f"pending  {v.key}: an upload was interrupted. Look for it in YouTube Studio: if it's there, put its id "
                  "in youtube.json and set status to private; if not, delete the entry.")  # fmt: skip
        elif rec and rec["status"] != "deleted":
            print(f"{rec['status']:<8} {v.key}: https://youtu.be/{rec['id']}")
        elif p := problems(v, videos, state):
            print(f"blocked  {v.key}:\n" + "".join(f"           - {x}\n" for x in p), end="")
        else:
            todo.append(v)
            print(f"ready    {v.key}\n           «{v.title}» in playlist «{v.subject_name}»")

    if not (args.upload or args.publish):
        new_playlists = {v.subject_id for v in todo} - set(state["playlists"])
        units = 51 * len(todo) + 50 * len(new_playlists)
        print(f"\nDry run. --upload would upload {len(todo)} video(s) as private (YouTube allows 100 uploads a day) "
              f"and use about {units} of the 10 000 daily units for playlists.")  # fmt: skip
        for v in todo:
            print(f"\n--- {v.title}\n{description(v, load_chapters(v))}")
        return

    from googleapiclient.errors import HttpError

    yt = youtube()
    linked = 0
    try:
        check_channel(yt, state)
        if args.upload:
            for v in todo:
                upload_one(yt, state, v)
        linked += finish(yt, state, keys)
        if args.publish:
            publish(yt, state, keys)
            linked += finish(yt, state, keys)
    except HttpError as e:
        if any(r in (e.content or b"").decode(errors="replace") for r in QUOTA_ERRORS):
            sys.exit("YouTube's daily quota is used up. It resets at midnight Pacific time: run the same command again then.")
        raise
    if args.upload:
        print("\nCommit video/youtube.json now: it is the only record of what was uploaded.")
    if linked:
        print("\nNext: server/venv/bin/python video/catalog.py, run the KB tests, commit youtube.json and the KB, deploy.")


if __name__ == "__main__":
    main()
