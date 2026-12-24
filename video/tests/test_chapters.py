import pytest

from enkel.chapters import Chapters, stamp, youtube_problems


@pytest.mark.parametrize("seconds, shown", [(0, "0:00"), (9.99, "0:09"), (65.9, "1:05"), (136.99999999999937, "2:17"), (600, "10:00")])
def test_stamp(seconds, shown):
    assert stamp(seconds) == shown


def test_youtube_accepts_three_long_chapters_from_zero():
    assert youtube_problems([("Intro", 0), ("A", 30), ("B", 60)]) == []


def test_youtube_problems():
    assert youtube_problems([("Intro", 2), ("A", 5)]) == [
        "only 2 chapters; YouTube needs 3",
        "the first chapter must start at 0:00",
        "«Intro» is 3.0 s; YouTube needs 10 s",
    ]


def test_first_render_records_and_second_shows_the_times(tmp_path, monkeypatch):
    monkeypatch.delenv("DRAFT", raising=False)
    first = Chapters("Scene", tmp_path)
    assert first.shown("A") is None
    for title, t in (("Intro", 0.0), ("A", 12.4), ("B", 75.0)):
        first.start(title, t)
    assert first.save() == "0:00 Intro\n0:12 A\n1:15 B"

    second = Chapters("Scene", tmp_path)
    assert (second.shown("A"), second.shown("B")) == ("0:12", "1:15")


def test_draft_times_are_kept_apart(tmp_path, monkeypatch):
    monkeypatch.setenv("DRAFT", "1")
    draft = Chapters("Scene", tmp_path)
    draft.start("A", 5.0)
    draft.save()
    monkeypatch.delenv("DRAFT")
    assert Chapters("Scene", tmp_path).shown("A") is None


def test_final_marker_only_after_a_render_with_final_times(tmp_path, monkeypatch):
    monkeypatch.delenv("DRAFT", raising=False)

    def render(times):
        c = Chapters("Scene", tmp_path)
        for title, t in times:
            c.start(title, t)
        c.save()
        return c.path.with_suffix(".final")

    final = render([("Intro", 0.0), ("A", 12.0)])
    assert not final.exists()  # first render: the agenda had no times
    assert render([("Intro", 0.0), ("A", 12.0)]).exists()
    assert not render([("Intro", 0.0), ("A", 14.0)]).exists()  # a change moved A: the shown 0:12 was stale
