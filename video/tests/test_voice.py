import base64
from pathlib import Path

import httpx
import pytest
from manim_voiceover.helper import remove_bookmarks
from manim_voiceover.tracker import AUDIO_OFFSET_RESOLUTION, TimeInterpolator

from enkel import voice
from enkel.voice import ElevenLabsTimestamps, SilentDraft, speech_service, word_boundaries

ENV_KEYS = ("ELEVEN_API_KEY", "ELEVEN_VOICE_ID", "ELEVEN_MODEL_ID", "DRAFT")


@pytest.fixture(autouse=True)
def video_dir(tmp_path, monkeypatch):
    """No real video/.env, no keys from the shell, and no network in any test."""
    monkeypatch.setattr(voice, "VIDEO_DIR", tmp_path)  # load_dotenv now reads tmp_path/.env
    monkeypatch.setattr(voice, "CACHE_DIR", tmp_path / "voice_cache")
    for key in ENV_KEYS:
        monkeypatch.setenv(key, "")  # registers the original value, so teardown also undoes load_dotenv's writes
        monkeypatch.delenv(key)

    def no_network(*args, **kwargs):
        raise AssertionError("a test tried to call ElevenLabs")

    monkeypatch.setattr(httpx, "post", no_network)
    return tmp_path


def _timed(text: str, seconds_per_char: float = 0.1):
    chars = list(text)
    starts = [i * seconds_per_char for i in range(len(chars))]
    ends = [s + seconds_per_char for s in starts]
    return chars, starts, ends


def test_one_boundary_per_word_plus_end():
    wbs = word_boundaries(*_timed("x er  lik"))
    assert [w["text_offset"] for w in wbs] == [0, 2, 6, 9]
    assert wbs[1]["audio_offset"] == int(0.2 * AUDIO_OFFSET_RESOLUTION)
    assert wbs[-1]["audio_offset"] == int(0.9 * AUDIO_OFFSET_RESOLUTION)


def test_empty_alignment_gives_no_boundaries():
    assert word_boundaries([], [], []) == []


def test_bookmark_lands_on_its_word():
    # The tracker measures a bookmark as its character offset in the bookmark-free text.
    text = "Først a, så <bookmark mark='B'/>b til slutt."
    plain = remove_bookmarks(text)
    offset = text.index("<bookmark")
    interp = TimeInterpolator(word_boundaries(*_timed(plain, 0.05)))
    assert abs(interp.interpolate(offset) - offset * 0.05) < 1e-9


# --- ElevenLabsTimestamps: settings ---


def test_missing_api_key_raises():
    with pytest.raises(RuntimeError, match="ELEVEN_API_KEY"):
        ElevenLabsTimestamps(voice_id="v1")


def test_missing_voice_id_raises_instead_of_falling_back(monkeypatch):
    monkeypatch.setenv("ELEVEN_API_KEY", "k")
    with pytest.raises(ValueError, match="ELEVEN_VOICE_ID"):
        ElevenLabsTimestamps()


def test_keys_come_from_dot_env_in_the_video_dir(video_dir):
    (video_dir / ".env").write_text("ELEVEN_API_KEY=from-file\nELEVEN_VOICE_ID=voice-from-file\n")
    svc = ElevenLabsTimestamps(cache_dir=video_dir / "c")
    assert (svc.api_key, svc.voice_id, svc.model_id, svc.language_code) == (
        "from-file",
        "voice-from-file",
        "eleven_v4_turbo",
        "no",
    )


def test_speech_service_is_silent_only_with_draft_1(monkeypatch, video_dir):
    monkeypatch.setenv("DRAFT", "1")
    assert isinstance(speech_service("S"), SilentDraft)
    for value in ("0", "true"):
        monkeypatch.setenv("DRAFT", value)
        with pytest.raises(RuntimeError, match="ELEVEN_API_KEY"):  # no key: fails, never a silent video
            speech_service("S")


def test_new_scene_gets_turbo_and_cached_scene_keeps_its_model(monkeypatch, video_dir):
    monkeypatch.setenv("ELEVEN_API_KEY", "k")
    monkeypatch.setenv("ELEVEN_VOICE_ID", "v")
    assert speech_service("NewScene").model_id == "eleven_v4_turbo"
    old = video_dir / "voice_cache" / "OldScene"
    old.mkdir(parents=True)
    (old / "cache.json").write_text('[{"input_data": {"input_text": "Hei.", "model_id": "eleven_v4"}}]')
    assert speech_service("OldScene").model_id == "eleven_v4"  # a re-render must hit its v4 cache


def test_each_scene_gets_its_own_cache_folder(monkeypatch, video_dir):
    # parallel renders must not share cache.json
    monkeypatch.setenv("ELEVEN_API_KEY", "k")
    monkeypatch.setenv("ELEVEN_VOICE_ID", "v")
    a, b = speech_service("SceneA"), speech_service("SceneB")
    assert Path(a.cache_dir) == video_dir / "voice_cache" / "SceneA"
    assert Path(b.cache_dir) == video_dir / "voice_cache" / "SceneB"
    monkeypatch.setenv("DRAFT", "1")
    assert Path(speech_service("SceneA").cache_dir) == video_dir / "media" / "draft_voice" / "SceneA"


# --- ElevenLabsTimestamps: request and cache (fake httpx.post) ---

FAKE_MP3 = b"ID3-fake-audio"


def _fake_elevenlabs(calls: list):
    def post(url, **kwargs):
        calls.append((url, kwargs))
        chars, starts, ends = _timed(kwargs["json"]["text"], 0.05)
        alignment = {
            "characters": chars,
            "character_start_times_seconds": starts,
            "character_end_times_seconds": ends,
        }
        return httpx.Response(
            200,
            json={
                "audio_base64": base64.b64encode(FAKE_MP3).decode(),
                "alignment": alignment,
                "normalized_alignment": alignment,
            },
        )

    return post


@pytest.fixture
def eleven(monkeypatch, video_dir):
    """A service with a fake API, and the list of requests it made."""
    monkeypatch.setenv("ELEVEN_API_KEY", "k")
    calls: list = []
    monkeypatch.setattr(httpx, "post", _fake_elevenlabs(calls))
    return ElevenLabsTimestamps(voice_id="v1", model_id="m1", cache_dir=video_dir / "cache"), calls


# VoiceoverScene goes through _wrap_generate_from_text, which also writes cache.json.
# SpeechService stores cache_dir as a str.
def test_posts_the_bookmark_free_text_and_saves_audio_and_timings(eleven):
    svc, calls = eleven
    data = svc._wrap_generate_from_text("x er lik <bookmark mark='A'/>minus b.")

    plain = "x er lik minus b."
    [(url, kw)] = calls
    assert url == "https://api.elevenlabs.io/v1/text-to-speech/v1/with-timestamps"
    assert kw["json"] == {"text": plain, "model_id": "m1", "language_code": "no"}
    assert kw["headers"] == {"xi-api-key": "k"}
    assert kw["params"] == {"output_format": "mp3_44100_128"}
    assert (Path(svc.cache_dir) / data["original_audio"]).read_bytes() == FAKE_MP3
    assert [w["text_offset"] for w in data["word_boundaries"]] == [0, 2, 5, 9, 15, len(plain)]


def _rerender(svc, **kw):
    """A fresh service on the same cache: what the next render of the scene gets."""
    kw = {"voice_id": "v1", "model_id": "m1", **kw}
    return ElevenLabsTimestamps(cache_dir=svc.cache_dir, **kw)


def test_same_text_is_paid_for_once_and_another_voice_again(eleven):
    svc, calls = eleven
    text = "x er lik <bookmark mark='A'/>minus b."
    first = svc._wrap_generate_from_text(text)
    second = _rerender(svc)._wrap_generate_from_text(text)
    assert len(calls) == 1
    assert (second["original_audio"], second["word_boundaries"]) == (first["original_audio"], first["word_boundaries"])

    _rerender(svc, voice_id="v2")._wrap_generate_from_text(text)
    _rerender(svc, model_id="m2")._wrap_generate_from_text(text)
    assert [url.split("/")[-2] for url, _ in calls] == ["v1", "v2", "v1"]
    assert [kw["json"]["model_id"] for _, kw in calls] == ["m1", "m1", "m2"]


def test_cache_hit_keeps_the_new_bookmark_positions(eleven):
    # Moving a bookmark without changing the words must not buy new audio, but the tracker reads
    # bookmark positions from data["input_text"] (manim_voiceover/tracker.py:_process_bookmarks),
    # so a cache hit must hand back the text the scene passed now, not the cached one.
    svc, calls = eleven
    svc._wrap_generate_from_text("Først a, så <bookmark mark='B'/>b til slutt.")
    moved = "Først a, <bookmark mark='B'/>så b til slutt."
    data = _rerender(svc)._wrap_generate_from_text(moved)
    assert len(calls) == 1
    assert data["input_text"] == moved


def test_each_clip_is_sent_with_the_line_before_it(eleven):
    svc, calls = eleven
    svc._wrap_generate_from_text("Først <bookmark mark='A'/>dette.")
    svc._wrap_generate_from_text("Så det.")
    assert "previous_text" not in calls[0][1]["json"]
    assert calls[1][1]["json"]["previous_text"] == "Først dette."


def test_rerender_hits_the_cache_along_the_chain_and_rebuys_after_an_edit(eleven):
    svc, calls = eleven
    for line in ("En.", "To.", "Tre."):
        svc._wrap_generate_from_text(line)
    again = _rerender(svc)
    for line in ("En.", "To.", "Tre."):
        again._wrap_generate_from_text(line)
    assert len(calls) == 3  # unchanged scene: free

    edited = _rerender(svc)
    for line in ("En.", "To, endret.", "Tre."):
        edited._wrap_generate_from_text(line)
    # the edited line and the one after it (its previous_text changed) are bought again
    assert [kw["json"]["text"] for _, kw in calls[3:]] == ["To, endret.", "Tre."]


def test_api_error_raises_and_caches_nothing(eleven, monkeypatch):
    svc, _ = eleven
    monkeypatch.setattr(httpx, "post", lambda url, **kw: httpx.Response(401, text="invalid_api_key"))
    with pytest.raises(RuntimeError, match="ElevenLabs 401: invalid_api_key"):
        svc._wrap_generate_from_text("hei")
    assert list(Path(svc.cache_dir).iterdir()) == []


def _flaky(calls: list, failures: list):
    """Raise each exception in failures once, then answer like the fake API."""
    ok = _fake_elevenlabs(calls)

    def post(url, **kwargs):
        if failures:
            calls.append((url, kwargs))
            raise failures.pop(0)
        return ok(url, **kwargs)

    return post


def test_failed_connects_are_retried(eleven, monkeypatch):
    svc, calls = eleven
    monkeypatch.setattr(voice.time, "sleep", lambda s: None)
    monkeypatch.setattr(httpx, "post", _flaky(calls, [httpx.ConnectTimeout("t"), httpx.ConnectError("e")]))
    data = svc._wrap_generate_from_text("hei")
    assert len(calls) == 3
    assert (Path(svc.cache_dir) / data["original_audio"]).read_bytes() == FAKE_MP3


def test_connects_give_up_after_three_tries(eleven, monkeypatch):
    svc, calls = eleven
    monkeypatch.setattr(voice.time, "sleep", lambda s: None)
    monkeypatch.setattr(httpx, "post", _flaky(calls, [httpx.ConnectTimeout("t")] * 3))
    with pytest.raises(httpx.ConnectTimeout):
        svc._wrap_generate_from_text("hei")
    assert len(calls) == 3


def test_read_timeout_is_not_retried(eleven, monkeypatch):
    # the request reached ElevenLabs and may have been billed: retrying could pay twice
    svc, calls = eleven
    monkeypatch.setattr(httpx, "post", _flaky(calls, [httpx.ReadTimeout("r")]))
    with pytest.raises(httpx.ReadTimeout):
        svc._wrap_generate_from_text("hei")
    assert len(calls) == 1


# --- SilentDraft ---


def test_silent_draft_timings_span_the_plain_text_and_the_audio(tmp_path):
    from pydub import AudioSegment

    text = "x er lik <bookmark mark='A'/>minus b."
    plain = remove_bookmarks(text)
    data = SilentDraft(cache_dir=tmp_path)._wrap_generate_from_text(text)

    wbs = data["word_boundaries"]
    seconds = len(plain) * SilentDraft.SECONDS_PER_CHAR
    assert wbs[-1]["text_offset"] == len(plain)
    assert wbs[-1]["audio_offset"] == int(seconds * AUDIO_OFFSET_RESOLUTION)
    audio = AudioSegment.from_file(tmp_path / data["original_audio"])
    assert abs(audio.duration_seconds - seconds) < 0.1
