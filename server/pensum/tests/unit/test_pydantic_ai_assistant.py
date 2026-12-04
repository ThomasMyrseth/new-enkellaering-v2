"""PydanticAIAssistant with a scripted FunctionModel. Never calls OpenAI: model requests are disabled for the module."""

from __future__ import annotations

import pytest
from pydantic_ai import models
from pydantic_ai.exceptions import UsageLimitExceeded
from pydantic_ai.messages import (
    ModelRequest,
    ModelResponse,
    TextPart,
    ToolCallPart,
    ToolReturnPart,
    UserPromptPart,
)
from pydantic_ai.models.function import AgentInfo, FunctionModel
from pydantic_ai.usage import RequestUsage

from pensum.infrastructure.pydantic_ai_assistant import USAGE_LIMITS, PydanticAIAssistant, agent
from pensum.tests.tutoring_fakes import golden_curriculum
from pensum.tutoring.application.knowledge_tools import KnowledgeTools
from pensum.tutoring.application.ports import AssistantRequest
from pensum.tutoring.domain.chat import AssistantUnavailable, MessageRole, Role

models.ALLOW_MODEL_REQUESTS = False

CONTEXT = "# Matematikk S2 (VG3) – Integrasjon (kb:s2/integrasjon)\nKAPITTELKONTEKST-MARKØR"
HISTORY = (
    (MessageRole.USER, "Hva er et integral?"),
    (MessageRole.ASSISTANT, "Et integral er et areal."),
)


@pytest.fixture(autouse=True)
def no_openai_key(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)


class SpyTools(KnowledgeTools):
    def __init__(self):
        super().__init__(golden_curriculum(), "s2")
        self.searches: list[tuple[str, bool]] = []

    def search_kb(self, query, only_this_subject=False):
        self.searches.append((query, only_this_subject))
        return super().search_kb(query, only_this_subject)


def _request(role=Role.STUDENT, history=HISTORY, question="Hvordan regner jeg ut arealet?") -> AssistantRequest:
    return AssistantRequest(
        role=role,
        subject_name="Matematikk S2",
        stage="VG3",
        chapter_context_md=CONTEXT,
        history=history,
        question=question,
    )


class Script:
    """Records what the model saw on each call and answers from a list of responses."""

    def __init__(self, *responses):
        self.responses = list(responses)
        self.seen: list[tuple[list, AgentInfo]] = []

    def __call__(self, messages, info):
        self.seen.append((list(messages), info))
        r = self.responses.pop(0) if len(self.responses) > 1 else self.responses[0]
        return r(messages) if callable(r) else r


def _run(script, request=None, tools=None):
    tools = tools or SpyTools()
    with agent.override(model=FunctionModel(script)):
        return PydanticAIAssistant("gpt-test").answer(request or _request(), tools), tools


def test_tool_call_then_final_answer():
    def final(messages):
        (ret,) = [p for p in messages[-1].parts if isinstance(p, ToolReturnPart)]
        assert ret.tool_name == "search_kb"
        refs = [hit["ref"] for hit in ret.content]
        return ModelResponse(
            parts=[TextPart(f"Se [temaet]({refs[0]}).")],
            usage=RequestUsage(input_tokens=150, output_tokens=30),
        )

    script = Script(
        ModelResponse(
            parts=[ToolCallPart("search_kb", {"query": "bestemt integral", "only_this_subject": True})],
            usage=RequestUsage(input_tokens=100, output_tokens=20),
        ),
        final,
    )
    reply, tools = _run(script)

    assert tools.searches == [("bestemt integral", True)]
    assert reply.text_md.startswith("Se [temaet](kb:s2/")
    assert (reply.input_tokens, reply.output_tokens) == (250, 50)  # summed over both model requests
    assert len(script.seen) == 2


def test_history_and_question_reach_the_model_in_order():
    script = Script(ModelResponse(parts=[TextPart("ok")]))
    _run(script)
    messages, _ = script.seen[0]
    assert isinstance(messages[0], ModelRequest) and isinstance(messages[1], ModelResponse)
    assert [p.content for p in messages[0].parts if isinstance(p, UserPromptPart)] == ["Hva er et integral?"]
    assert [p.content for p in messages[1].parts if isinstance(p, TextPart)] == ["Et integral er et areal."]
    assert [p.content for p in messages[-1].parts if isinstance(p, UserPromptPart)] == ["Hvordan regner jeg ut arealet?"]
    assert len(messages) == 3


def test_empty_history_sends_only_the_question():
    script = Script(ModelResponse(parts=[TextPart("ok")]))
    _run(script, _request(history=()))
    messages, _ = script.seen[0]
    assert len(messages) == 1
    assert [p.content for p in messages[0].parts if isinstance(p, UserPromptPart)] == ["Hvordan regner jeg ut arealet?"]


@pytest.mark.parametrize("role, role_word", [(Role.STUDENT, "elev"), (Role.TEACHER, "lærer")])
def test_instructions_have_chapter_context_latex_rule_and_role(role, role_word):
    script = Script(ModelResponse(parts=[TextPart("ok")]))
    _run(script, _request(role=role))
    _, info = script.seen[0]
    assert "KAPITTELKONTEKST-MARKØR" in info.instructions
    assert "Valgt fag: Matematikk S2 (VG3)" in info.instructions
    assert "Skriv all matematikk i LaTeX" in info.instructions
    assert "\\frac{a}{b}" in info.instructions
    assert f"Du snakker med en {role_word}" in info.instructions
    assert {t.name for t in info.function_tools} == {"search_kb", "read_doc", "list_curriculum"}


def test_openai_does_not_store_the_chat():
    script = Script(ModelResponse(parts=[TextPart("ok")]))
    _run(script)
    _, info = script.seen[0]
    assert info.model_settings["openai_store"] is False


def test_read_doc_and_list_curriculum_tools_use_the_knowledge_base():
    def final(messages):
        returns = {p.tool_name: p.content for p in messages[-1].parts if isinstance(p, ToolReturnPart)}
        assert "Bestemt integral og areal" in returns["read_doc"]
        assert "Matematikk S2 (VG3, kb:s2)" in returns["list_curriculum"]
        return ModelResponse(parts=[TextPart("ok")])

    script = Script(
        ModelResponse(
            parts=[
                ToolCallPart("read_doc", {"ref": "kb:s2/integrasjon/bestemt-integral-og-areal"}, tool_call_id="a"),
                ToolCallPart("list_curriculum", {}, tool_call_id="b"),
            ]
        ),
        final,
    )
    reply, _ = _run(script)
    assert reply.text_md == "ok"


def test_a_model_that_loops_on_tool_calls_hits_the_request_limit():
    script = Script(ModelResponse(parts=[ToolCallPart("list_curriculum", {})]))
    with pytest.raises(AssistantUnavailable) as e:
        _run(script)
    assert isinstance(e.value.__cause__, UsageLimitExceeded)
    assert len(script.seen) == USAGE_LIMITS.request_limit == 6


def test_a_runaway_token_count_hits_the_token_limit():
    script = Script(
        ModelResponse(parts=[ToolCallPart("list_curriculum", {})], usage=RequestUsage(input_tokens=70_000, output_tokens=1))
    )
    with pytest.raises(AssistantUnavailable) as e:
        _run(script)
    assert isinstance(e.value.__cause__, UsageLimitExceeded)
    assert len(script.seen) == 1


def test_a_model_error_becomes_assistant_unavailable():
    def boom(messages, info):
        raise RuntimeError("provider down")

    with pytest.raises(AssistantUnavailable) as e:
        with agent.override(model=FunctionModel(boom)):
            PydanticAIAssistant("gpt-test").answer(_request(), SpyTools())
    assert isinstance(e.value.__cause__, RuntimeError)


def test_without_an_override_no_real_request_is_made_and_it_fails_as_unavailable():
    # No OPENAI_API_KEY and ALLOW_MODEL_REQUESTS = False: must fail cleanly, never reach OpenAI.
    with pytest.raises(AssistantUnavailable):
        PydanticAIAssistant("gpt-test").answer(_request(), SpyTools())
