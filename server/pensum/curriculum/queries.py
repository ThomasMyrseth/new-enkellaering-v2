"""Read API of the curriculum context. Everything here sees published subjects only.

Other code (routes, the tutoring context, the AI tools) uses this class, never the files or the parser.
"""

from __future__ import annotations

from functools import cached_property

from pensum.curriculum.model import (
    Chapter,
    Figure,
    KbRef,
    SearchHit,
    Subject,
    Task,
    Topic,
)
from pensum.curriculum.ports import KnowledgeBase
from pensum.curriculum.search import SearchIndex


MAX_LESSON_RULES = 50


class InvalidRulePick(ValueError):
    """A lesson's rule picks name something that doesn't exist (or isn't published), or there are too many."""


class CurriculumQueries:
    def __init__(self, kb: KnowledgeBase):
        self._kb = kb

    @cached_property
    def _published(self) -> tuple[Subject, ...]:
        subjects = [s for s in self._kb.subjects() if s.published]
        return tuple(sorted(subjects, key=lambda s: (s.order, s.id)))

    @cached_property
    def _index(self) -> SearchIndex:
        return SearchIndex(self._published)

    # --- lookups -------------------------------------------------------------------

    def catalog(self) -> tuple[Subject, ...]:
        return self._published

    def subject(self, subject_id: str) -> Subject | None:
        return next((s for s in self._published if s.id == subject_id), None)

    def chapter(self, subject_id: str, chapter_id: str) -> tuple[Subject, Chapter] | None:
        s = self.subject(subject_id)
        c = s.chapter(chapter_id) if s else None
        return (s, c) if s and c else None

    def topic(self, subject_id: str, chapter_id: str, topic_id: str) -> tuple[Subject, Chapter, Topic] | None:
        found = self.chapter(subject_id, chapter_id)
        t = found[1].topic(topic_id) if found else None
        return (*found, t) if found and t else None

    def task(
        self, subject_id: str, chapter_id: str, topic_id: str, task_id: str
    ) -> tuple[Subject, Chapter, Topic, Task] | None:
        found = self.topic(subject_id, chapter_id, topic_id)
        k = found[2].task(task_id) if found else None
        return (*found, k) if found and k else None

    def figure(self, subject_id: str, chapter_id: str, figure_id: str) -> tuple[Subject, Chapter, Figure] | None:
        found = self.chapter(subject_id, chapter_id)
        f = found[1].figure(figure_id) if found else None
        return (*found, f) if found and f else None

    def figure_html(self, subject_id: str, chapter_id: str, figure_id: str) -> str | None:
        if not self.figure(subject_id, chapter_id, figure_id):
            return None
        return self._kb.figure_html(subject_id, chapter_id, figure_id)

    def resolve_rules(self, picks: object) -> list[dict]:
        """Validate the rules a teacher ticked for a lesson and snapshot their names from the KB.

        `picks`: [{subject_id, chapter_id, topic_id, rule_id}, ...] from the client. Names always come from the KB, never
        from the client. Duplicates are dropped, order is kept. Raises InvalidRulePick.
        """
        if not isinstance(picks, list):
            raise InvalidRulePick("pensum må være en liste")
        if len(picks) > MAX_LESSON_RULES:  # before any work: the list comes straight from the client
            raise InvalidRulePick(f"maks {MAX_LESSON_RULES} pensumvalg per time")
        keys = ("subject_id", "chapter_id", "topic_id", "rule_id")
        out: list[dict] = []
        seen: set[tuple[str, ...]] = set()
        for pick in picks:
            if not isinstance(pick, dict) or not all(isinstance(pick.get(k), str) for k in keys):
                raise InvalidRulePick("hvert pensumvalg trenger subject_id, chapter_id, topic_id og rule_id")
            key = tuple(pick[k] for k in keys)
            if key in seen:
                continue
            seen.add(key)
            found = self.topic(*key[:3])
            rule = found[2].rule(key[3]) if found else None
            if rule is None:
                raise InvalidRulePick(f"finner ikke pensumvalget {'/'.join(key)}")
            s, c, t = found
            out.append({
                "subject_id": s.id, "chapter_id": c.id, "topic_id": t.id, "rule_id": rule.id,
                "subject": s.name, "chapter": c.title, "topic": t.title, "rule": rule.label_md,
            })
        if len(out) > MAX_LESSON_RULES:
            raise InvalidRulePick(f"maks {MAX_LESSON_RULES} pensumvalg per time")
        return out

    # --- refs, search, documents for the AI ------------------------------------------

    def resolve(self, ref: str) -> tuple[KbRef, str] | None:
        """Parse a kb ref and return it with a display title, or None if it doesn't exist (or isn't published)."""
        r = KbRef.parse(ref)
        if r is None:
            return None
        if r.kind == "subject":
            s = self.subject(r.subject_id)
            return (r, s.name) if s else None
        if r.kind == "chapter":
            f = self.chapter(r.subject_id, r.chapter_id)
            return (r, f"{f[0].name}: {f[1].title}") if f else None
        if r.kind == "topic":
            f = self.topic(r.subject_id, r.chapter_id, r.topic_id)
            return (r, f[2].title) if f else None
        if r.kind == "task":
            f = self.task(r.subject_id, r.chapter_id, r.topic_id, r.task_id)
            return (r, f[3].title) if f else None
        f = self.figure(r.subject_id, r.chapter_id, r.figure_id)
        return (r, f[2].title) if f else None

    def search(self, query: str, subject_id: str | None = None, limit: int = 5) -> list[SearchHit]:
        return self._index.search(query, subject_id, limit)

    def read(self, ref: str) -> str | None:
        """Markdown for a chapter or topic ref (the AI's read_doc tool). Tasks and figures resolve to their topic/chapter."""
        r = KbRef.parse(ref)
        if r is None or r.kind == "subject":
            s = self.subject(r.subject_id) if r else None
            if not s:
                return None
            lines = [f"# {s.name} ({s.stage}, læreplan {s.curriculum_code})", s.description_md, "", "Kapitler:"]
            lines += [f"- {c.title} (kb:{s.id}/{c.id})" for c in s.chapters]
            return "\n".join(lines)
        # A task or figure ref must exist too, so the AI can't read content through a made-up id.
        if r.kind != "chapter" and r.kind != "topic" and self.resolve(ref) is None:
            return None
        if r.kind in ("chapter", "figure"):
            f = self.chapter(r.subject_id, r.chapter_id)
            return self.chapter_markdown(*f) if f else None
        f = self.topic(r.subject_id, r.chapter_id, r.topic_id)
        if not f:
            return None
        s, c, t = f
        return f"# {s.name} – {c.title} – {t.title} (kb:{s.id}/{c.id}/{t.id})\n\n{t.body_md}"

    @staticmethod
    def chapter_markdown(subject: Subject, chapter: Chapter) -> str:
        """Chapter overview for prompts: aims, topics with their rules and key points, and the task list."""
        out = [f"# {subject.name} ({subject.stage}) – {chapter.title} (kb:{subject.id}/{chapter.id})", chapter.intro_md]
        out += ["", "## Kompetansemål"] + [f"- {a}" for a in chapter.aims]
        for t in chapter.topics:
            out += ["", f"## Tema: {t.title} (kb:{subject.id}/{chapter.id}/{t.id})", t.rules_md, t.key_points_md]
            for k in t.tasks:
                src = f" – bygger på {k.source.exam}, del {k.source.part}, oppgave {k.source.task}" if k.source else ""
                out.append(f"- Oppgave: {k.title}{src} (kb:{subject.id}/{chapter.id}/{t.id}/oppgave/{k.id})")
        for fig in chapter.figures:
            out.append(f"- Figur: {fig.title} (kb:{subject.id}/{chapter.id}/figur/{fig.id})")
        return "\n".join(out)
