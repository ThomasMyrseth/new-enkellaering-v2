import json
import os

import pytest

import upload
from pensum.infrastructure.file_knowledge_base import split_frontmatter  # on sys.path via catalog
from upload import Video, add_link, default_title, description, scene_info

TOPIC = "---\ntittel: Andregradslikninger\nrekkefølge: 1\n---\nEn andregradslikning …\n"


@pytest.mark.parametrize(
    "label, subject, title",
    [
        ("abc-formelen", "Matematikk 1T", "Hva er abc-formelen? | 1T matematikk"),
        ("Cosinussetningen", "Matematikk 1T", "Hva er cosinussetningen? | 1T matematikk"),
        ("ABC-regelen", "Matematikk R1", "Hva er ABC-regelen? | R1 matematikk"),
    ],
)
def test_default_title(label, subject, title):
    assert default_title(label, subject) == title


def test_scene_info_reads_class_exam_and_title_without_running_manim(tmp_path):
    scene = tmp_path / "regel.py"
    scene.write_text(
        '"""Regel.\n\nExam task: Eksamen 1T vår 2025 (MAT1021, LK20), del 1,\n    oppgave 5c, Utdanningsdirektoratet, PDF page 15.\n"""\n'
        'TITLE = "Slik bruker du regelen | 1T matematikk"\n'
        "class Tri(VGroup): pass\n"
        "class Regel(VoiceoverScene): pass\n"
    )
    assert scene_info(scene) == (
        "Regel",
        "Eksamen 1T vår 2025 (MAT1021, LK20), del 1, oppgave 5c",
        "Slik bruker du regelen | 1T matematikk",
    )


def test_scene_info_without_exam_line_or_title(tmp_path):
    scene = tmp_path / "regel.py"
    scene.write_text('"""Regel."""\nclass Regel(VoiceoverScene): pass\n')
    assert scene_info(scene) == ("Regel", None, None)


def make_video(root, stem="abc_formelen", cls="AbcFormelen", subject="1t"):
    scene = root / "scenes" / subject / "andregradslikninger" / f"{stem}.py"
    scene.parent.mkdir(parents=True, exist_ok=True)
    scene.write_text("")
    return Video(
        scene=scene,
        cls=cls,
        exam="Eksamen 1T vår 2023 (MAT1021, LK20), del 1, oppgave 2",
        title="Hva er abc-formelen? | 1T matematikk",
        subject_id=subject,
        subject_name="Matematikk 1T",
        rule_id=stem.replace("_", "-"),
        label="abc-formelen",
        topic_file=root / "andregradslikninger.md",
        topic_url="https://www.enkellaering.no/pensum/1t/likninger-og-ulikheter/andregradslikninger",
    )


def test_description(tmp_path):
    text = description(make_video(tmp_path), [("Intro", 0.0), ("Et eksempel", 79.87), ("Oppsummering", 332.47)])
    assert text.startswith("Hva er abc-formelen? En gjennomgang for Matematikk 1T")
    assert "\n0:00 Intro\n1:19 Et eksempel\n5:32 Oppsummering\n" in text
    assert "Øv mer på Pensumhjelp: https://www.enkellaering.no/pensum/1t/likninger-og-ulikheter/andregradslikninger" in text
    assert "Eksamensoppgaven er fra Eksamen 1T vår 2023 (MAT1021, LK20), del 1, oppgave 2, Utdanningsdirektoratet." in text
    assert "AI-generert" in text


def test_description_never_contains_angle_brackets(tmp_path):
    v = make_video(tmp_path)
    v.exam = "Eksamen 1T, oppgave <2>"
    assert "<" not in description(v, [("Intro", 0.0)]) and ">" not in description(v, [("Intro", 0.0)])


def test_add_link_goes_into_the_frontmatter_the_kb_parser_reads():
    url = "https://www.youtube.com/watch?v=abcdefghijk"
    text = add_link(TOPIC, "abc-formelen", url)
    meta, body = split_frontmatter(None, text)
    assert meta["video-abc-formelen"] == url
    assert body == split_frontmatter(None, TOPIC)[1]
    assert add_link(text, "abc-formelen", url) == text  # a rerun changes nothing
    with pytest.raises(ValueError, match="already links"):
        add_link(text, "abc-formelen", "https://www.youtube.com/watch?v=zzzzzzzzzzz")
    with pytest.raises(ValueError, match="no frontmatter"):
        add_link("En andregradslikning …\n", "abc-formelen", url)


@pytest.fixture
def video_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(upload, "VIDEO", tmp_path)
    return tmp_path


EMPTY = {"playlists": {}, "videos": {}}


def rendered(v, final=True):
    v.chapters_file.parent.mkdir(parents=True, exist_ok=True)
    v.chapters_file.write_text(json.dumps({"Intro": 0.0, "A": 30.0, "B": 60.0}))
    if final:
        v.chapters_file.with_suffix(".final").touch()
    v.mp4.parent.mkdir(parents=True, exist_ok=True)
    v.mp4.write_bytes(b"")  # written last, as manim writes the mp4 after the chapter times
    return v


def test_problems_until_the_final_render_has_final_times(video_dir):
    v = make_video(video_dir)
    assert upload.problems(v, [v], EMPTY) == [f"no final render: ./render.sh {v.key} AbcFormelen final"]
    rendered(v, final=False)
    assert upload.problems(v, [v], EMPTY) == [
        f"the agenda times of the last 60 fps render were not final: ./render.sh {v.key} AbcFormelen final"
    ]
    v.chapters_file.with_suffix(".final").touch()
    assert upload.problems(v, [v], EMPTY) == []


def test_problems_when_the_chapter_times_are_newer_than_the_render(video_dir):
    # a later 480p60 pass rewrote the shared 60 fps times, and its 1080p pass never finished
    v = rendered(make_video(video_dir))
    os.utime(v.mp4, (1, 1))
    assert any("older than the scene, its chapter times" in p for p in upload.problems(v, [v], EMPTY))


def test_problems_when_two_scenes_share_a_file_name(video_dir):
    a = make_video(video_dir, subject="1t")
    b = make_video(video_dir, subject="1p-y")
    assert any("overwrite each other" in p for p in upload.problems(a, [a, b], EMPTY))


def test_problems_when_the_rule_already_has_a_video(video_dir):
    v = rendered(make_video(video_dir))
    renamed = {"videos": {"scenes/1t/x/old_name.py": {**record("private"), "subject": "1t"}}}
    assert any("was the scene renamed" in p for p in upload.problems(v, [v], renamed))
    v.video_url = "https://www.youtube.com/watch?v=abcdefghijk"
    assert any("already links" in p for p in upload.problems(v, [v], EMPTY))


@pytest.mark.parametrize("label", [r"Typen \frac{0}{0}", "Andregradsulikhet med a > 0", "Tangenten i $(a, f(a))$"])
def test_problems_when_the_rule_name_has_latex_or_angle_brackets(video_dir, label):
    v = rendered(make_video(video_dir))
    v.label, v.title = label, default_title(label, "Matematikk 1T")
    assert any("set TITLE" in p for p in upload.problems(v, [v], EMPTY))
    v.title = "Hvordan finner du den horisontale asymptoten? | 1T matematikk"  # TITLE set in the scene
    assert not any("set TITLE" in p for p in upload.problems(v, [v], EMPTY))
    assert label not in upload.tags(v) and "1T matematikk" in upload.tags(v)


def test_tags_start_with_a_plain_rule_name(tmp_path):
    assert upload.tags(make_video(tmp_path))[0] == "abc-formelen"


class FakeYouTube:
    """Records writes; every insert returns a new id. The video's uploadStatus and update's answer can be set."""

    def __init__(self, upload_status="processed", update_error=None):
        self.calls = []
        self.upload_status = upload_status
        self.update_error = update_error

    def __getattr__(self, resource):
        def collection():
            self._resource = resource
            return self

        return collection

    def insert(self, **kw):
        self.calls.append((self._resource, "insert", kw["body"]))
        return Request({"id": f"ID{len(self.calls)}"})

    def update(self, **kw):
        self.calls.append((self._resource, "update", kw["body"]))
        if self.update_error:
            raise self.update_error
        return Request({})

    def list(self, **kw):
        if self._resource == "videos":
            return Request({"items": [{"status": {"uploadStatus": self.upload_status}}]})
        return Request({"items": []})


class Request:
    def __init__(self, answer):
        self.answer = answer

    def execute(self, num_retries=0):
        return self.answer


@pytest.fixture
def repo(tmp_path, monkeypatch):
    monkeypatch.setattr(upload, "REPO", tmp_path)
    monkeypatch.setattr(upload, "STATE", tmp_path / "youtube.json")
    (tmp_path / "andregradslikninger.md").write_text(TOPIC_FILE.read_text())
    return tmp_path


TOPIC_FILE = upload.KB / "1t" / "likninger-og-ulikheter" / "andregradslikninger.md"


def yt_id(rule):
    return (rule.replace("-", "") + "x" * 11)[:11]  # YouTube ids are 11 characters; the KB parser checks


def record(status, rule="abc-formelen"):
    return {"id": yt_id(rule), "status": status, "subject": "1t", "rule": rule, "topic_file": "andregradslikninger.md"}


def links(repo):
    return {k: v for k, v in split_frontmatter(None, (repo / "andregradslikninger.md").read_text())[0].items() if k.startswith("video-")}


def test_finish_makes_one_playlist_per_subject_and_links_only_public(repo):
    yt = FakeYouTube()
    state = {"playlists": {}, "videos": {"a.py": record("private"), "b.py": record("public", rule="diskriminanten")}}
    assert upload.finish(yt, state, {"a.py", "b.py"}) == 1
    assert [(r, m) for r, m, _ in yt.calls] == [("playlists", "insert"), ("playlistItems", "insert"), ("playlistItems", "insert")]
    assert yt.calls[0][2]["snippet"]["title"] == "Matematikk 1T"
    assert yt.calls[0][2]["status"] == {"privacyStatus": "public"}
    saved = json.loads((repo / "youtube.json").read_text())
    assert saved["playlists"] == {"1t": "ID1"}
    assert all(v["in_playlist"] for v in saved["videos"].values())
    assert links(repo) == {"video-diskriminanten": f"https://www.youtube.com/watch?v={yt_id('diskriminanten')}"}

    yt.calls.clear()
    assert upload.finish(yt, state, {"a.py", "b.py"}) == 0  # a rerun does nothing again
    assert yt.calls == []


def test_a_brand_new_playlist_that_still_answers_404_is_retried(repo, monkeypatch):
    from googleapiclient.errors import HttpError
    from httplib2 import Response

    not_yet = HttpError(Response({"status": 404}), b'{"error": {"errors": [{"reason": "playlistNotFound"}]}}')

    class NewPlaylist(FakeYouTube):
        misses = 2

        def list(self, **kw):
            return NotYet(self) if self._resource == "playlistItems" else super().list(**kw)

    class NotYet(Request):
        def __init__(self, yt):
            super().__init__({"items": []})
            self.yt = yt

        def execute(self, num_retries=0):
            if self.yt.misses:
                self.yt.misses -= 1
                raise not_yet
            return self.answer

    monkeypatch.setattr(upload.time, "sleep", lambda s: None)
    state = {"playlists": {}, "videos": {"a.py": record("private")}}
    yt = NewPlaylist()
    upload.finish(yt, state, {"a.py"})
    assert [(r, m) for r, m, _ in yt.calls] == [("playlists", "insert"), ("playlistItems", "insert")]
    assert state["videos"]["a.py"]["in_playlist"]

    always = NewPlaylist()
    always.misses = 99
    state = {"playlists": {"1t": "PL"}, "videos": {"a.py": record("private")}}
    with pytest.raises(HttpError):  # a playlist deleted in Studio still fails loudly
        upload.finish(always, state, {"a.py"})


def test_finish_waits_for_youtube_to_process_the_video(repo):
    state = {"playlists": {"1t": "PL"}, "videos": {"a.py": {**record("public"), "in_playlist": True}}}
    assert upload.finish(FakeYouTube(upload_status="uploaded"), state, {"a.py"}) == 0
    assert links(repo) == {}
    assert upload.finish(FakeYouTube(), state, {"a.py"}) == 1


def test_link_that_would_break_the_kb_is_undone(repo):
    before = (repo / "andregradslikninger.md").read_text()
    with pytest.raises(SystemExit, match="would break"):
        upload.link(record("public", rule="no-such-rule"))
    assert (repo / "andregradslikninger.md").read_text() == before


def test_publish_only_the_picked_scenes(repo):
    yt = FakeYouTube()
    state = {"playlists": {"1t": "PL"}, "videos": {
        "a.py": {**record("private"), "in_playlist": True},
        "b.py": {**record("private", rule="diskriminanten"), "in_playlist": True},
    }}  # fmt: skip
    upload.publish(yt, state, {"a.py"})
    assert yt.calls == [("videos", "update", {"id": yt_id("abc-formelen"), "status": upload.video_status("public")})]
    assert (state["videos"]["a.py"]["status"], state["videos"]["b.py"]["status"]) == ("public", "private")
    assert upload.finish(yt, state, {"a.py"}) == 1
    assert links(repo) == {"video-abc-formelen": f"https://www.youtube.com/watch?v={yt_id('abc-formelen')}"}


def test_publish_marks_a_video_deleted_in_studio(repo):
    from googleapiclient.errors import HttpError
    from httplib2 import Response

    yt = FakeYouTube(update_error=HttpError(Response({"status": 404}), b'{"error": {"errors": [{"reason": "videoNotFound"}]}}'))
    state = {"playlists": {"1t": "PL"}, "videos": {"a.py": {**record("private"), "in_playlist": True}}}
    upload.publish(yt, state, {"a.py"})
    assert state["videos"]["a.py"]["status"] == "deleted"
    assert upload.finish(yt, state, {"a.py"}) == 0
