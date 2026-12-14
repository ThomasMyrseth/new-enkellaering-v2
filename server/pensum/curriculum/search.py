"""Keyword search over the knowledge base. Small enough (a few hundred topics) to rank in memory."""

from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass
from typing import Iterable, Sequence

from pensum.curriculum.model import SearchHit, Subject

_TOKEN = re.compile(r"[0-9a-zæøåéü]+")
_STOPWORDS = frozenset(
    "og i er det en et på til av for med som at de den om har kan ikke vi du jeg hva hvordan hvor "
    "når skal må fra eller så men også dette disse the a of to in is".split()
)
_MIN_PREFIX = 5  # "integral" matches "integrasjon"; short tokens must match exactly


def tokenize(text: str) -> list[str]:
    return [t for t in _TOKEN.findall(text.lower()) if t not in _STOPWORDS and len(t) > 1]


def _matches(query_token: str, doc_token: str) -> bool:
    if query_token == doc_token:
        return True
    if len(query_token) >= _MIN_PREFIX and len(doc_token) >= _MIN_PREFIX:
        return query_token[:_MIN_PREFIX] == doc_token[:_MIN_PREFIX]
    return False


@dataclass(frozen=True)
class _Doc:
    ref: str
    title: str
    subject_id: str
    title_tokens: tuple[str, ...]
    context_tokens: tuple[str, ...]  # subject + chapter names
    body_counts: Counter
    body_lines: tuple[str, ...]


class SearchIndex:
    def __init__(self, subjects: Sequence[Subject]):
        self._docs = list(self._build(subjects))

    @staticmethod
    def _build(subjects: Sequence[Subject]) -> Iterable[_Doc]:
        for s in subjects:
            for c in s.chapters:
                context = tuple(tokenize(f"{s.name} {c.title}"))
                chapter_body = "\n".join([c.intro_md, *c.aims])
                yield _Doc(
                    ref=f"{s.id}/{c.id}",
                    title=f"{s.name}: {c.title}",
                    subject_id=s.id,
                    title_tokens=tuple(tokenize(c.title)),
                    context_tokens=context,
                    body_counts=Counter(tokenize(chapter_body)),
                    body_lines=tuple(l for l in chapter_body.splitlines() if l.strip()),
                )
                for t in c.topics:
                    yield _Doc(
                        ref=f"{s.id}/{c.id}/{t.id}",
                        title=f"{s.name}: {c.title} – {t.title}",
                        subject_id=s.id,
                        title_tokens=tuple(tokenize(t.title)),
                        context_tokens=context,
                        body_counts=Counter(tokenize(t.body_md)),
                        body_lines=tuple(l for l in t.body_md.splitlines() if l.strip()),
                    )

    def search(self, query: str, subject_id: str | None = None, limit: int = 5) -> list[SearchHit]:
        q = tokenize(query)
        if not q:
            return []
        hits = []
        for d in self._docs:
            if subject_id and d.subject_id != subject_id:
                continue
            score = 0.0
            for qt in q:
                score += 3.0 * sum(1 for t in d.title_tokens if _matches(qt, t))
                score += 2.0 * sum(1 for t in d.context_tokens if _matches(qt, t))
                # cap body matches per query token so one repeated word can't dominate. Exact words count fully;
                # words that only share the 5-letter prefix ("grensene" for "grensekostnad") add at most 0.5,
                # less than one exact word, so they can't tie with it.
                exact = d.body_counts.get(qt, 0)
                prefix = sum(n for t, n in d.body_counts.items() if t != qt and _matches(qt, t))
                score += min(3, exact) + min(0.5, 0.25 * prefix)
            if score > 0:
                hits.append(SearchHit(d.ref, d.title, self._snippet(d, q), score))
        hits.sort(key=lambda h: (-h.score, h.ref))
        return hits[:limit]

    @staticmethod
    def _snippet(d: _Doc, q: list[str]) -> str:
        for line in d.body_lines:
            toks = tokenize(line)
            if any(_matches(qt, t) for qt in q for t in toks):
                return line.strip()[:240]
        return d.body_lines[0].strip()[:240] if d.body_lines else ""
