import ast
from pathlib import Path

import pytest

SCENES = sorted(Path(__file__).parent.parent.glob("scenes/*/*/*.py"))


@pytest.mark.parametrize("path", SCENES, ids=lambda p: p.stem)
def test_no_bookmark_is_read_aloud(path):
    """A `{mark(...)}` in a string part without the f prefix is spoken by the voice, and the render does not fail."""
    spoken = [
        node.lineno
        for node in ast.walk(ast.parse(path.read_text()))
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and "{mark(" in node.value
    ]
    assert not spoken, f"{path.name}: literal {{mark( on line(s) {spoken}; add the f prefix"
