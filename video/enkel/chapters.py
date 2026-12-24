"""Chapter times: recorded while a scene renders, shown in its agenda on the next render.

The agenda is on screen at the start of the video, before the later chapters exist, so a scene
renders twice: the first render records when each chapter starts, the second shows those times
(its audio is cached by then, so it costs nothing). save() warns if the shown times were stale.
The same times give the chapter list for the YouTube description.
"""

import json
import os
from pathlib import Path


def stamp(seconds: float) -> str:
    s = int(round(seconds, 3))  # renderer time sums frame steps: 136.99999999999937 is 2:17, not 2:16
    return f"{s // 60}:{s % 60:02d}"


def youtube_problems(chapters: list[tuple[str, float]]) -> list[str]:
    """Why YouTube would not turn this list into chapters: it needs 3+, from 0:00, each 10 s or longer."""
    problems = []
    if len(chapters) < 3:
        problems.append(f"only {len(chapters)} chapters; YouTube needs 3")
    if chapters and chapters[0][1] != 0:
        problems.append("the first chapter must start at 0:00")
    for (title, start), (_, end) in zip(chapters, chapters[1:]):
        if end - start < 10:
            problems.append(f"«{title}» is {end - start:.1f} s; YouTube needs 10 s")
    return problems


class Chapters:
    def __init__(self, scene_name: str, root: Path):
        from manim import config  # imported here so upload.py can use stamp() without loading manim

        # Timing depends on the frame rate and on draft vs real voice, so each keeps its own file.
        draft = "-draft" if os.environ.get("DRAFT") == "1" else ""
        self.path = root / "media" / "chapters" / f"{scene_name}-{config.frame_rate:g}fps{draft}.json"
        self.previous: dict[str, float] = json.loads(self.path.read_text()) if self.path.exists() else {}
        self.recorded: list[tuple[str, float]] = []

    def shown(self, title: str) -> str | None:
        """The start time to put in the agenda: from the last render, or None on the first."""
        t = self.previous.get(title)
        return None if t is None else stamp(t)

    def start(self, title: str, seconds: float):
        self.recorded.append((title, seconds))

    def save(self) -> str:
        from manim import logger

        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(dict(self.recorded), ensure_ascii=False, indent=2))
        stale = [t for t, s in self.recorded if self.shown(t) is not None and self.shown(t) != stamp(s)]
        missing = [t for t, _ in self.recorded if self.shown(t) is None]
        # upload.py only uploads a video whose last render showed final times
        final = self.path.with_suffix(".final")
        if stale or missing:
            final.unlink(missing_ok=True)
            logger.warning(
                "The agenda times are not final (%s). Render again: the audio is cached, so it is free.",
                ", ".join(stale + missing),
            )
        else:
            final.touch()
        for problem in youtube_problems(self.recorded):
            logger.warning("YouTube chapters: %s", problem)
        listing = "\n".join(f"{stamp(s)} {t}" for t, s in self.recorded)
        logger.info("YouTube chapters for the description:\n%s", listing)
        return listing
