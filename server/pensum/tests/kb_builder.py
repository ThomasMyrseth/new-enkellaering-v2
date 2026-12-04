"""Builds small knowledge bases on disk (tmp_path) for parser, query and route tests.

`valid_files()` returns {relative path: text} for one valid subject. Tests break one file and write it with `write()`.
"""

from __future__ import annotations

import shutil
import tempfile
from pathlib import Path

_GOLDEN_COPY: Path | None = None


def golden_root() -> Path:
    """A frozen copy of only s2/_fag.md + s2/integrasjon (the hand-made golden chapter).

    Tests that assert exact rankings or catalog shapes use this, so they don't change as the real KB grows.
    The real KB is still checked by test_knowledge_base_content.py.
    """
    global _GOLDEN_COPY
    if _GOLDEN_COPY is None:
        from pensum.container import KB_ROOT

        dst = Path(tempfile.mkdtemp(prefix="pensum-golden-"))
        (dst / "s2").mkdir()
        shutil.copy(KB_ROOT / "s2" / "_fag.md", dst / "s2" / "_fag.md")
        shutil.copytree(KB_ROOT / "s2" / "integrasjon", dst / "s2" / "integrasjon")
        _GOLDEN_COPY = dst
    return _GOLDEN_COPY

EXAM_TASK = r"""### eksamen-1: Regn ut integralet
- eksamen: S2 vår 2025
- dato: 2025-05-14
- del: 1
- oppgave: 1c
- poeng: 4
- pdf: https://example.no/s2.pdf
- side: 12
- løsningsforslag: https://example.no/losning

#### a)
Regn ut $\int_0^1 x\,dx$.

##### Hint
Bruk potensregelen.

##### Løsning
$\frac{1}{2}$

#### b)
Tolk svaret.

##### Hint
Tenk areal.

##### Løsning
Arealet under grafen.
"""


def practice_task(task_id: str, level: str) -> str:
    return (
        f"### {task_id}: Øving {task_id}\n- nivå: {level}\n\n"
        "#### a)\nFinn $\\int 2x\\,dx$.\n\n"
        "##### Hint\nPotensregelen.\n\n"
        "##### Løsning\n$x^2 + C$\n\n"
    )


def topic(title: str, order: int, exam: str = "", practice: str = "") -> str:
    return (
        f"---\ntittel: {title}\nrekkefølge: {order}\n---\n"
        f"Intro om {title}.\n\n"
        "## Regler\n- **Regel**: $$\\int_a^b f(x)\\,dx = F(b) - F(a)$$\n\n"
        "## Nøkkelpunkter\n- Husk konstanten.\n\n"
        f"## Eksamensoppgaver\n{exam}\n"
        f"## Øvingsoppgaver\n{practice}"
    )


def fag(navn: str, order: int, publisert: str) -> str:
    return (
        f"---\nnavn: {navn}\ntrinn: VG3\nlæreplan: MAT04-02\neksamenskode: REA3062\n"
        f"rekkefølge: {order}\npublisert: {publisert}\n---\nEt testfag om {navn}.\n"
    )


KAPITTEL = """---
tittel: Integrasjon
rekkefølge: 1
---
Intro til kapittelet.

## Kompetansemål
- forstå definisjonen av det bestemte integralet
- gjøre rede for analysens fundamentalteorem
"""

FIGURE = '<!doctype html>\n<html lang="nb"><head><title>En graf</title></head><body></body></html>\n'


def valid_files(subject: str = "fag", navn: str = "Matematikk T", order: int = 1, publisert: str = "ja") -> dict[str, str]:
    c = f"{subject}/integrasjon"
    return {
        f"{subject}/_fag.md": fag(navn, order, publisert),
        f"{c}/_kapittel.md": KAPITTEL,
        # order 1 sorts first although "areal" < "bestemt-integral" alphabetically
        f"{c}/bestemt-integral.md": topic("Bestemt integral", 1, EXAM_TASK, practice_task("oving-1", "lett")),
        f"{c}/areal.md": topic(
            "Areal mellom grafer", 2, practice=practice_task("oving-2", "middels") + practice_task("oving-3", "vanskelig")
        ),
        f"{c}/figurer/graf.html": FIGURE,
    }


def write(root: Path, files: dict[str, str]) -> Path:
    for rel, text in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return root
