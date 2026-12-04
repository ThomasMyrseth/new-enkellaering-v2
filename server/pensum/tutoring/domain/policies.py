"""Business rules for chat messages and spend. Pure Python."""

from __future__ import annotations

from dataclasses import dataclass

from pensum.tutoring.domain.chat import InvalidMessage, QuotaExceeded

MAX_MESSAGE_CHARS = 2000
HISTORY_WINDOW = 20  # messages sent to the model as history


def validate_user_message(text: str) -> str:
    text = (text or "").strip()
    if not text:
        raise InvalidMessage("Meldingen er tom.")
    if len(text) > MAX_MESSAGE_CHARS:
        raise InvalidMessage(f"Meldingen er for lang (maks {MAX_MESSAGE_CHARS} tegn).")
    return text


@dataclass(frozen=True)
class ChatQuotaPolicy:
    """Caps answers per user per hour, and for the whole site per day (bounds the OpenAI bill)."""

    hourly_per_user: int
    daily_total: int

    def check(self, user_answers_last_hour: int, site_answers_last_day: int) -> None:
        if user_answers_last_hour >= self.hourly_per_user:
            raise QuotaExceeded(f"Du har brukt opp {self.hourly_per_user} spørsmål denne timen. Prøv igjen litt senere.")
        if site_answers_last_day >= self.daily_total:
            raise QuotaExceeded("Pensumhjelp har nådd dagens grense. Prøv igjen i morgen.")
