"""Dependency rule for the pensum package: domain <- application <- infrastructure, enforced by scanning imports with ast."""

from __future__ import annotations

import ast
from importlib.util import resolve_name
from pathlib import Path

import pytest

SERVER = Path(__file__).resolve().parents[3]
PENSUM = SERVER / "pensum"

FRAMEWORKS = ("flask", "sqlalchemy", "pydantic_ai", "openai", "db")
RULES = {
    "pensum/curriculum": ("pensum.infrastructure", *FRAMEWORKS, "supabase"),
    "pensum/tutoring/domain": ("pensum.tutoring.application", "pensum.infrastructure", *FRAMEWORKS),
    "pensum/tutoring/application": ("pensum.infrastructure", *FRAMEWORKS),
    # The answer checker reads untrusted student input: no sympy (parse_expr RCE) and no subprocess.
    "pensum/practice/domain": (
        "pensum.practice.application",
        "pensum.tutoring",
        "pensum.infrastructure",
        *FRAMEWORKS,
        "supabase",
        "sympy",
        "subprocess",
    ),
    "pensum/practice/application": ("pensum.tutoring", "pensum.infrastructure", *FRAMEWORKS, "supabase"),
}


def imports(path: Path, root: Path = SERVER) -> list[tuple[int, str]]:
    """(line, absolute module) for every import in a file. Relative imports are resolved against its package."""
    package = ".".join(path.relative_to(root).parent.parts)
    found = []
    for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"), filename=str(path))):
        if isinstance(node, ast.Import):
            found += [(node.lineno, a.name) for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            base = resolve_name("." * node.level + (node.module or ""), package) if node.level else node.module
            found.append((node.lineno, base))
            # `from pensum import infrastructure` imports the submodule pensum.infrastructure
            found += [(node.lineno, f"{base}.{a.name}") for a in node.names if a.name != "*"]
    return found


def _is_under(module: str, forbidden: str) -> bool:
    return module == forbidden or module.startswith(forbidden + ".")


def violations(files: list[Path], forbidden: tuple[str, ...], root: Path = SERVER) -> list[str]:
    found: dict[tuple[Path, int, str], str] = {}  # one report per import line and forbidden package
    for f in files:
        for line, module in imports(f, root):
            for bad in forbidden:
                if _is_under(module, bad):
                    found.setdefault((f, line, bad), module)
    return [f"{f.relative_to(root)}:{line}: imports {module} (forbidden: {bad})" for (f, line, bad), module in found.items()]


def _py_files(layer: str) -> list[Path]:
    d = SERVER / layer
    return sorted(p for p in d.rglob("*.py") if "__pycache__" not in p.parts) if d.is_dir() else []


@pytest.mark.parametrize("layer", RULES)
def test_layer_imports_respect_dependency_rule(layer):
    problems = violations(_py_files(layer), RULES[layer])
    assert not problems, "\n".join(problems)


# The files each layer must contain, so a moved or renamed folder can't make the rule pass vacuously.
EXPECTED_FILES = {
    "pensum/curriculum": {"model.py", "ports.py", "search.py", "queries.py"},
    "pensum/tutoring/domain": {"chat.py", "policies.py", "repository.py"},
    "pensum/tutoring/application": {"ports.py", "use_cases.py", "knowledge_tools.py", "prompts.py"},
    "pensum/practice/domain": {"answer_check.py", "grading.py"},
    "pensum/practice/application": {"ports.py", "use_cases.py"},
}


@pytest.mark.parametrize("layer", RULES)
def test_every_layer_is_scanned(layer):
    assert EXPECTED_FILES[layer] <= {p.name for p in _py_files(layer)}


def test_scanner_catches_absolute_relative_and_submodule_imports(tmp_path):
    bad = tmp_path / "pensum" / "curriculum" / "bad.py"
    bad.parent.mkdir(parents=True)
    bad.write_text(
        "import flask\n"
        "from ..infrastructure.file_knowledge_base import FileKnowledgeBase\n"
        "from pensum import infrastructure\n"
        "import db.session\n"
        "from sqlalchemy.orm import Session\n"
        "import dbutils\n"  # not db
        "from . import model\n"
        "def f():\n    import openai\n",  # function-level imports count too
        encoding="utf-8",
    )
    found = violations([bad], RULES["pensum/curriculum"], root=tmp_path)
    assert [v.split(": imports ")[1].split(" (")[0] for v in found] == [
        "flask",
        "pensum.infrastructure.file_knowledge_base",
        "pensum.infrastructure",
        "db.session",
        "sqlalchemy.orm",
        "openai",
    ]
    assert found[0].startswith("pensum/curriculum/bad.py:1: ")
