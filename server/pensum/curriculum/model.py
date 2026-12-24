"""Value objects for the knowledge base. Pure Python: no framework or I/O imports."""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

STAGES = ("7. trinn", "8. trinn", "9. trinn", "10. trinn", "VG1", "VG2", "VG3")
TASK_KINDS = ("eksamen", "oving")
LEVELS = ("lett", "middels", "vanskelig")
ANSWER_KINDS = ("tall", "uttrykk", "løsninger", "tekst")
ANSWER_FORMS = ("faktorisert",)  # `form:` under an `uttrykk:` answer


@dataclass(frozen=True)
class ExamSource:
    """The real exam task an exam-style task is built on."""

    exam: str  # "S2 vår 2025"
    date: str  # ISO date, "2025-05-14"
    part: str  # "1" or "2" (Del)
    task: str  # "1", "1c"
    points: str | None
    pdf_url: str
    pdf_page: int
    solution_url: str


@dataclass(frozen=True)
class Answer:
    """One line of a part's `##### Svar` block. Raw strings: the parser never evaluates math."""

    kind: str  # one of ANSWER_KINDS
    value: str  # "2,5", "2x(x-3)", "-2; 4"; "" for tekst (self-check only)
    tolerance: str | None = None  # tall only: "0,01" from "2,5 ± 0,01"
    form: str | None = None  # uttrykk only: one of ANSWER_FORMS
    label: str | None = None  # `[x] tall: -2`: names the answer box; any label makes the part's lines ordered


@dataclass(frozen=True)
class TaskPart:
    label: str  # "a)"
    prompt_md: str
    hint_md: str
    solution_md: str
    answers: tuple[Answer, ...] = ()  # never sent by the public Pensumhjelp routes


@dataclass(frozen=True)
class Task:
    id: str
    title: str
    kind: str  # "eksamen" | "oving"
    level: str | None  # practice tasks only
    source: ExamSource | None  # exam tasks only
    parts: tuple[TaskPart, ...]
    rule_ids: tuple[str, ...] = ()  # from `- regel: <id>[, <id>]`; ids of the topic's rules


@dataclass(frozen=True)
class McOption:
    text_md: str
    correct: bool
    explanation_md: str


@dataclass(frozen=True)
class McQuestion:
    """A multiple-choice question from a topic's `## Flervalg` section: 4 options, exactly one correct."""

    id: str
    rule_ids: tuple[str, ...]
    stem_md: str
    options: tuple[McOption, ...]


@dataclass(frozen=True)
class RuleItem:
    """One named rule from a topic's `## Regler` list (`- **Delvis integrasjon**: …`). The unit a teacher ticks for a lesson."""

    id: str  # slug of the label, unique within the topic
    label_md: str  # "Delvis integrasjon"; may hold inline math ($n$)
    video_url: str | None = None  # YouTube explainer, from the topic's `video-<id>` frontmatter key


@dataclass(frozen=True)
class Topic:
    id: str
    title: str
    order: int
    intro_md: str
    rules_md: str
    key_points_md: str
    tasks: tuple[Task, ...]
    body_md: str  # the file body without `##### Svar` blocks and `## Flervalg`, for read_doc and search
    rules: tuple[RuleItem, ...] = ()
    mc_questions: tuple[McQuestion, ...] = ()  # never sent by the public Pensumhjelp routes

    def task(self, task_id: str) -> Task | None:
        return next((t for t in self.tasks if t.id == task_id), None)

    def rule(self, rule_id: str) -> RuleItem | None:
        return next((r for r in self.rules if r.id == rule_id), None)


@dataclass(frozen=True)
class Figure:
    id: str
    title: str


@dataclass(frozen=True)
class Chapter:
    id: str
    title: str
    order: int
    intro_md: str
    aims: tuple[str, ...]
    topics: tuple[Topic, ...]
    figures: tuple[Figure, ...]

    def topic(self, topic_id: str) -> Topic | None:
        return next((t for t in self.topics if t.id == topic_id), None)

    def figure(self, figure_id: str) -> Figure | None:
        return next((f for f in self.figures if f.id == figure_id), None)


@dataclass(frozen=True)
class Subject:
    id: str
    name: str
    stage: str
    curriculum_code: str
    exam_code: str
    order: int
    published: bool
    description_md: str
    chapters: tuple[Chapter, ...]

    def chapter(self, chapter_id: str) -> Chapter | None:
        return next((c for c in self.chapters if c.id == chapter_id), None)


@dataclass(frozen=True)
class SearchHit:
    ref: str  # kb ref, e.g. "s2/integrasjon/ubestemt-integral"
    title: str
    snippet: str
    score: float


_ASCII = str.maketrans({"æ": "ae", "ø": "o", "å": "a"})


def slugify(text: str) -> str:
    """ASCII slug: "Delbrøkoppspalting" -> "delbrokoppspalting", "$x$ på begge sider" -> "x-pa-begge-sider"."""
    text = unicodedata.normalize("NFKD", text.lower().translate(_ASCII)).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


# --- kb references --------------------------------------------------------------

_SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
_REF_PATTERNS = {
    "task": re.compile(rf"^({_SLUG})/({_SLUG})/({_SLUG})/oppgave/({_SLUG})\Z"),
    "figure": re.compile(rf"^({_SLUG})/({_SLUG})/figur/({_SLUG})\Z"),
    "topic": re.compile(rf"^({_SLUG})/({_SLUG})/({_SLUG})\Z"),
    "chapter": re.compile(rf"^({_SLUG})/({_SLUG})\Z"),
    "subject": re.compile(rf"^({_SLUG})\Z"),
}
SLUG_RE = re.compile(rf"^{_SLUG}\Z")


@dataclass(frozen=True)
class KbRef:
    """A parsed `kb:` reference. Only slugs are accepted, so a ref can never name a file path."""

    kind: str  # subject | chapter | topic | task | figure
    subject_id: str
    chapter_id: str | None = None
    topic_id: str | None = None
    task_id: str | None = None
    figure_id: str | None = None

    @staticmethod
    def parse(ref: str) -> KbRef | None:
        ref = ref.strip().removeprefix("kb:").strip("/")
        m = _REF_PATTERNS["task"].match(ref)
        if m:
            return KbRef("task", m[1], m[2], topic_id=m[3], task_id=m[4])
        m = _REF_PATTERNS["figure"].match(ref)
        if m:
            return KbRef("figure", m[1], m[2], figure_id=m[3])
        m = _REF_PATTERNS["topic"].match(ref)
        if m:
            return KbRef("topic", m[1], m[2], topic_id=m[3])
        m = _REF_PATTERNS["chapter"].match(ref)
        if m:
            return KbRef("chapter", m[1], m[2])
        m = _REF_PATTERNS["subject"].match(ref)
        if m:
            return KbRef("subject", m[1])
        return None

    def __str__(self) -> str:
        if self.kind == "task":
            return f"{self.subject_id}/{self.chapter_id}/{self.topic_id}/oppgave/{self.task_id}"
        if self.kind == "figure":
            return f"{self.subject_id}/{self.chapter_id}/figur/{self.figure_id}"
        if self.kind == "topic":
            return f"{self.subject_id}/{self.chapter_id}/{self.topic_id}"
        if self.kind == "chapter":
            return f"{self.subject_id}/{self.chapter_id}"
        return self.subject_id
