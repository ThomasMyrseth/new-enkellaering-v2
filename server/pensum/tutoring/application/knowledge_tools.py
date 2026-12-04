"""The tools the AI may call, implemented on the curriculum context's public queries."""

from __future__ import annotations

import re

from pensum.curriculum.queries import CurriculumQueries
from pensum.tutoring.domain.chat import Attachment

MAX_ATTACHMENTS = 6
_KB_LINK = re.compile(r"\]\(\s*(kb:[^)\s]+)\s*\)")


class KnowledgeTools:
    def __init__(self, curriculum: CurriculumQueries, subject_id: str):
        self._curriculum = curriculum
        self._subject_id = subject_id

    def search_kb(self, query: str, only_this_subject: bool = False) -> list[dict]:
        """Keyword search over every published subject (or only the chat's subject)."""
        hits = self._curriculum.search(query, self._subject_id if only_this_subject else None, limit=6)
        return [{"ref": f"kb:{h.ref}", "title": h.title, "snippet": h.snippet} for h in hits]

    def read_doc(self, ref: str) -> str:
        """Markdown for a subject, chapter or topic (a task or figure ref returns its topic or chapter)."""
        text = self._curriculum.read(ref)
        return text if text is not None else f"Fant ikke {ref} i kunnskapsbasen."

    def list_curriculum(self) -> str:
        """Every published subject with its stage and chapters, to tell what is pensum where."""
        lines = []
        for s in self._curriculum.catalog():
            chapters = ", ".join(c.title for c in s.chapters) or "(ingen kapitler ennå)"
            lines.append(f"- {s.name} ({s.stage}, kb:{s.id}): {chapters}")
        return "\n".join(lines)

    def extract_attachments(self, text_md: str) -> tuple[Attachment, ...]:
        """kb: links in an answer that point at something real become cards. Unknown links are dropped."""
        seen: dict[str, Attachment] = {}
        for raw in _KB_LINK.findall(text_md):
            found = self._curriculum.resolve(raw)
            if not found:
                continue
            ref, title = found
            key = str(ref)
            if key not in seen:
                seen[key] = Attachment(ref=key, kind=ref.kind, title=title)
            if len(seen) >= MAX_ATTACHMENTS:
                break
        return tuple(seen.values())
