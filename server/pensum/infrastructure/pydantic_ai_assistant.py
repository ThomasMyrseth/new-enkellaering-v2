"""AssistantModel implemented with PydanticAI and the OpenAI Responses API."""

from __future__ import annotations

import logging
from dataclasses import dataclass

from pydantic_ai import Agent, ModelRequest, ModelResponse, RunContext, TextPart, UserPromptPart
from pydantic_ai.models.openai import OpenAIResponsesModelSettings
from pydantic_ai.usage import UsageLimits

from pensum.tutoring.application.knowledge_tools import KnowledgeTools
from pensum.tutoring.application.ports import AssistantReply, AssistantRequest
from pensum.tutoring.application.prompts import build_instructions
from pensum.tutoring.domain.chat import AssistantUnavailable, MessageRole

# One answer may take a few tool rounds; these caps bound cost and runaway loops.
USAGE_LIMITS = UsageLimits(request_limit=6, total_tokens_limit=60_000)


@dataclass
class AssistantDeps:
    tools: KnowledgeTools
    instructions: str


agent = Agent(deps_type=AssistantDeps, output_type=str)


@agent.instructions
def _instructions(ctx: RunContext[AssistantDeps]) -> str:
    return ctx.deps.instructions


@agent.tool
def search_kb(ctx: RunContext[AssistantDeps], query: str, only_this_subject: bool = False) -> list[dict]:
    """Søk i kunnskapsbasen (pensum for alle fag fra 7. trinn til VG3). Returnerer treff med kb:-referanse,
    tittel og utdrag. Sett only_this_subject=True for å søke bare i det valgte faget."""
    return ctx.deps.tools.search_kb(query, only_this_subject)


@agent.tool
def read_doc(ctx: RunContext[AssistantDeps], ref: str) -> str:
    """Les et fag, et kapittel eller et tema fra kunnskapsbasen, gitt en kb:-referanse fra search_kb
    eller list_curriculum (for eksempel kb:s2/integrasjon/bestemt-integral-og-areal)."""
    return ctx.deps.tools.read_doc(ref)


@agent.tool
def list_curriculum(ctx: RunContext[AssistantDeps]) -> str:
    """List alle fag med trinn og kapitler. Bruk dette for å avgjøre om noe er pensum på et trinn."""
    return ctx.deps.tools.list_curriculum()


def _history(request: AssistantRequest) -> list:
    messages = []
    for role, text in request.history:
        if role is MessageRole.USER:
            messages.append(ModelRequest(parts=[UserPromptPart(content=text)]))
        else:
            messages.append(ModelResponse(parts=[TextPart(content=text)]))
    return messages


class PydanticAIAssistant:
    """Implements pensum.tutoring.application.ports.AssistantModel."""

    def __init__(self, model_name: str, reasoning_effort: str = "medium"):
        self._model_name = model_name
        self._settings = OpenAIResponsesModelSettings(
            openai_reasoning_effort=reasoning_effort,
            openai_store=False,  # don't keep students' chats at OpenAI; we send the history ourselves
        )

    def answer(self, request: AssistantRequest, tools: KnowledgeTools) -> AssistantReply:
        try:
            result = agent.run_sync(
                request.question,
                # A model name, resolved per run: a fresh client per call, so run_sync in several
                # gunicorn threads never shares one HTTP client.
                model=f"openai-responses:{self._model_name}",
                model_settings=self._settings,
                deps=AssistantDeps(tools=tools, instructions=build_instructions(request)),
                message_history=_history(request),
                usage_limits=USAGE_LIMITS,
            )
        except Exception as e:  # provider errors, usage limits, malformed output: all mean "no answer"
            logging.exception("Pensumhjelp model call failed")
            raise AssistantUnavailable("Pensumhjelp kunne ikke svare akkurat nå. Prøv igjen om litt.") from e
        usage = result.usage
        return AssistantReply(
            text_md=result.output,
            input_tokens=int(usage.input_tokens or 0),
            output_tokens=int(usage.output_tokens or 0),
        )
