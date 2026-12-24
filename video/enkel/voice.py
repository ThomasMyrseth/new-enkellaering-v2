"""ElevenLabs speech for manim-voiceover, timed by ElevenLabs' own character timestamps.

We don't use the plugin's ElevenLabsService: it pins the legacy elevenlabs<0.3 SDK, silently
falls back to another voice when the voice id is unknown, and needs Whisper for word timing.
"""

import base64
import json
import os
import time
from contextlib import contextmanager
from pathlib import Path

import httpx
from dotenv import load_dotenv
from manim_voiceover import VoiceoverScene as PluginVoiceoverScene
from manim_voiceover.helper import remove_bookmarks
from manim_voiceover.services.base import SpeechService, initialize_speech_service
from manim_voiceover.tracker import AUDIO_OFFSET_RESOLUTION

VIDEO_DIR = Path(__file__).resolve().parent.parent
CACHE_DIR = VIDEO_DIR / "voice_cache"  # paid audio: kept apart from media/, which holds throwaway renders
API = "https://api.elevenlabs.io/v1/text-to-speech/{voice_id}/with-timestamps"
CONNECT_ATTEMPTS = 3
BLOCK_PAUSE = 1.0  # seconds of silence after each spoken block: room to take in a step (user feedback 2026-12-23)
DEFAULT_MODEL = "eleven_v4_turbo"  # half the credits of eleven_v4; the user heard no difference (2026-12-23)


def word_boundaries(chars: list[str], starts: list[float], ends: list[float]) -> list[dict]:
    """One boundary at the first character of each word, plus one at the end of the text.

    Offsets count characters of the bookmark-free text, which is what the tracker measures
    bookmark positions in, so a bookmark lands on the time its word is spoken.
    """
    if not chars:
        return []
    out = [
        {
            "audio_offset": int(starts[i] * AUDIO_OFFSET_RESOLUTION),
            "text_offset": i,
            "word_length": 1,
            "text": ch,
            "boundary_type": "Word",
        }
        for i, ch in enumerate(chars)
        if not ch.isspace() and (i == 0 or chars[i - 1].isspace())
    ]
    out.append(
        {
            "audio_offset": int(ends[-1] * AUDIO_OFFSET_RESOLUTION),
            "text_offset": len(chars),
            "word_length": 1,
            "text": "",
            "boundary_type": "Word",
        }
    )
    return out


class VoiceoverScene(PluginVoiceoverScene):
    """The plugin's scene plus a pause after every voiceover block, so the video breathes between steps.
    The name stays VoiceoverScene: upload.py finds a scene by that base class."""

    @contextmanager
    def voiceover(self, *args, **kwargs):
        with super().voiceover(*args, **kwargs) as tracker:
            yield tracker
        self.wait(BLOCK_PAUSE)


def speech_service(scene: str) -> SpeechService:
    """DRAFT=1 gives silent audio for checking layout and timing without spending ElevenLabs credits.

    Each scene keeps its audio in its own folder, so several scenes can render at once without
    overwriting each other's cache index (manim-voiceover rewrites cache.json on every clip).
    """
    load_dotenv(VIDEO_DIR / ".env")
    if os.environ.get("DRAFT") == "1":
        return SilentDraft(cache_dir=VIDEO_DIR / "media" / "draft_voice" / scene)
    return ElevenLabsTimestamps(cache_dir=CACHE_DIR / scene, model_id=cached_model(CACHE_DIR / scene))


def cached_model(cache_dir: Path) -> str | None:
    """The model a scene's paid audio was made with, so a video never mixes two models
    and a re-render of an older scene still hits its cache."""
    index = cache_dir / "cache.json"
    if not index.exists():
        return None
    for entry in json.loads(index.read_text()):
        if model := entry.get("input_data", {}).get("model_id"):
            return model
    return None


class SilentDraft(SpeechService):
    SECONDS_PER_CHAR = 0.07  # roughly Norwegian TTS pace, so draft timing resembles the real thing

    def __init__(self, **kwargs):
        kwargs.setdefault("cache_dir", VIDEO_DIR / "media" / "draft_voice")
        initialize_speech_service(self, kwargs)

    def generate_from_text(self, text, cache_dir=None, path=None, **kwargs):
        from pydub import AudioSegment

        cache_dir = Path(cache_dir or self.cache_dir)
        plain = remove_bookmarks(text)
        input_data = {"input_text": plain, "service": "silent-draft"}
        audio_path = self.get_audio_basename(input_data) + ".mp3"
        seconds = max(1.0, len(plain) * self.SECONDS_PER_CHAR)
        AudioSegment.silent(duration=int(seconds * 1000)).export(cache_dir / audio_path, format="mp3")
        n = len(plain)
        starts = [i * seconds / n for i in range(n)]
        return {
            "input_text": text,
            "input_data": input_data,
            "original_audio": audio_path,
            "word_boundaries": word_boundaries(list(plain), starts, [seconds] * n),
        }


class ElevenLabsTimestamps(SpeechService):
    def __init__(
        self, voice_id: str | None = None, model_id: str | None = None, language_code: str = "no", **kwargs
    ):
        load_dotenv(VIDEO_DIR / ".env")
        self.api_key = os.environ.get("ELEVEN_API_KEY", "")
        if not self.api_key:
            raise RuntimeError("ELEVEN_API_KEY is missing: put it in video/.env")
        voice_id = voice_id or os.environ.get("ELEVEN_VOICE_ID", "")
        model_id = model_id or os.environ.get("ELEVEN_MODEL_ID", DEFAULT_MODEL)
        if not voice_id:
            raise ValueError("ELEVEN_VOICE_ID is missing: we never fall back to another voice")
        self.voice_id, self.model_id, self.language_code = voice_id, model_id, language_code
        kwargs.setdefault("cache_dir", CACHE_DIR)
        initialize_speech_service(self, kwargs)
        # The line spoken just before, sent as previous_text so the voice carries on instead of
        # starting each clip fresh. It is part of the cache key: a scene's clips come in a fixed order,
        # so an unchanged render still hits the cache, while editing a line also re-buys the next one.
        self.previous_text: str | None = None

    def generate_from_text(self, text, cache_dir=None, path=None, **kwargs):
        cache_dir = Path(cache_dir or self.cache_dir)
        input_text = remove_bookmarks(text)
        input_data = {
            "input_text": input_text,
            "service": "elevenlabs-timestamps",
            "voice_id": self.voice_id,
            "model_id": self.model_id,
            "language_code": self.language_code,
        }
        if self.previous_text:
            input_data["previous_text"] = self.previous_text
        previous, self.previous_text = self.previous_text, input_text
        cached = self.get_cached_result(input_data, cache_dir)
        if cached is not None:
            # same words, same audio; but bookmarks may have moved, and the tracker reads them from input_text
            return {**cached, "input_text": text}

        payload = {"text": input_text, "model_id": self.model_id, "language_code": self.language_code}
        if previous:
            payload["previous_text"] = previous

        for attempt in range(1, CONNECT_ATTEMPTS + 1):
            try:
                r = httpx.post(
                    API.format(voice_id=self.voice_id),
                    params={"output_format": "mp3_44100_128"},
                    headers={"xi-api-key": self.api_key},
                    json=payload,
                    timeout=120,
                )
                break
            # Retry only failed connects: the request never reached ElevenLabs, so nothing was charged.
            # A read timeout may have been billed, so it is not retried.
            except (httpx.ConnectError, httpx.ConnectTimeout):
                if attempt == CONNECT_ATTEMPTS:
                    raise
                time.sleep(5 * attempt)
        if r.status_code != 200:
            raise RuntimeError(f"ElevenLabs {r.status_code}: {r.text[:300]}")
        body = r.json()

        audio_path = str(path) if path else self.get_audio_basename(input_data) + ".mp3"
        (cache_dir / audio_path).write_bytes(base64.b64decode(body["audio_base64"]))
        a = body.get("alignment") or {}
        return {
            "input_text": text,
            "input_data": input_data,
            "original_audio": audio_path,
            "word_boundaries": word_boundaries(
                a.get("characters", []),
                a.get("character_start_times_seconds", []),
                a.get("character_end_times_seconds", []),
            ),
        }
