"""Composition root: the only place that knows which adapter implements which port."""

from __future__ import annotations

import os
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

from pensum.curriculum.queries import CurriculumQueries
from pensum.infrastructure.file_knowledge_base import FileKnowledgeBase
from pensum.tutoring.application.use_cases import ChatService
from pensum.tutoring.domain.policies import ChatQuotaPolicy

KB_ROOT = Path(__file__).resolve().parent.parent / "knowledge_base"


class SystemClock:
    def now(self) -> datetime:
        return datetime.now(timezone.utc)


@lru_cache(maxsize=1)
def curriculum() -> CurriculumQueries:
    # Built lazily on the first pensum request: a broken KB file then fails only the pensum routes.
    return CurriculumQueries(FileKnowledgeBase(KB_ROOT))


@lru_cache(maxsize=1)
def chats() -> ChatService:
    # Imported here so the public KB routes don't need the DB or PydanticAI to load.
    from pensum.infrastructure.pydantic_ai_assistant import PydanticAIAssistant
    from pensum.infrastructure.sql_chat_repository import SqlChatRepository, SqlUsageLedger
    from pensum.infrastructure.user_directory import SqlUserDirectory

    return ChatService(
        chats=SqlChatRepository(),
        usage=SqlUsageLedger(),
        users=SqlUserDirectory(),
        model=PydanticAIAssistant(
            model_name=os.getenv("OPENAI_MODEL", "gpt-6.2-sol"),
            reasoning_effort=os.getenv("OPENAI_REASONING_EFFORT", "medium"),
        ),
        curriculum=curriculum(),
        quota=ChatQuotaPolicy(
            hourly_per_user=int(os.getenv("PENSUM_CHAT_HOURLY_CAP", "30")),
            daily_total=int(os.getenv("PENSUM_CHAT_DAILY_CAP", "2000")),
        ),
        clock=SystemClock(),
    )


@lru_cache(maxsize=1)
def practice():
    # Imported here so the public KB routes don't need the DB to load.
    from pensum.infrastructure.sql_attempt_repository import SqlAttemptRepository, SqlLearnerDirectory
    from pensum.practice.application.use_cases import PracticeService

    return PracticeService(
        curriculum=curriculum(),
        attempts=SqlAttemptRepository(),
        learners=SqlLearnerDirectory(),
        clock=SystemClock(),
    )
