"""Driven port for the curriculum context."""

from __future__ import annotations

from typing import Protocol, Sequence

from pensum.curriculum.model import Subject


class KnowledgeBase(Protocol):
    """Read-only source of the knowledge base. Implemented by infrastructure (files on disk)."""

    def subjects(self) -> Sequence[Subject]:
        """Every subject, published or not, with all chapters, topics, tasks and figures."""
        ...

    def figure_html(self, subject_id: str, chapter_id: str, figure_id: str) -> str | None:
        """The raw HTML of a figure, or None if it does not exist."""
        ...
