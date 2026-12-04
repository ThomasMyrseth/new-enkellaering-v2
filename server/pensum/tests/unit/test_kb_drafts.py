"""A broken draft subject (publisert: nei) is skipped; a broken published subject still fails loudly."""

from __future__ import annotations

import pytest

from pensum.infrastructure.file_knowledge_base import FileKnowledgeBase, KnowledgeBaseError
from pensum.tests.kb_builder import valid_files, write


def _broken(files: dict[str, str], subject: str) -> dict[str, str]:
    # a chapter folder with only _kapittel.md and no topic files does not parse
    chapter = next(p for p in files if p.startswith(f"{subject}/") and p.endswith("/_kapittel.md"))
    broken = dict(files)
    broken[chapter.replace(chapter.split("/")[1], "tom-kapittel", 1)] = files[chapter]
    return broken


def test_broken_draft_is_skipped_and_published_subjects_still_load(tmp_path):
    files = {**valid_files("ok", publisert="ja"), **_broken(valid_files("utkast", publisert="nei"), "utkast")}
    subjects = FileKnowledgeBase(write(tmp_path, files)).subjects()
    assert [s.id for s in subjects] == ["ok"]


def test_broken_published_subject_raises(tmp_path):
    files = {**valid_files("ok", publisert="ja"), **_broken(valid_files("feil", publisert="ja"), "feil")}
    with pytest.raises(KnowledgeBaseError, match="no topic files"):
        FileKnowledgeBase(write(tmp_path, files)).subjects()
