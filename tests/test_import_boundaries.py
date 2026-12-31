"""The inner layers must not import vendor SDKs or outer layers."""

import ast
import sys
from collections.abc import Iterator
from pathlib import Path

import pytest

SRC = Path(__file__).resolve().parent.parent / "src"
PACKAGE = "biotechnologylab"

# Layers that each layer may import. None means no restriction. A new folder needs an entry here.
ALLOWED: dict[str, set[str] | None] = {
    "": set(),
    "domain": {"domain"},
    "ports": {"domain", "ports"},
    "application": {"domain", "ports", "application"},
    "adapters": None,
    "bootstrap": None,
}


def imported(tree: ast.Module, package: list[str]) -> Iterator[str]:
    """Yield the absolute dotted name of everything a module imports."""
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            yield from (alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            base = package[: len(package) - node.level + 1] if node.level else []
            module = ".".join([*base, *([node.module] if node.module else [])])
            yield from (f"{module}.{alias.name}" for alias in node.names)


def violations(src: Path) -> list[str]:
    """Return every import below `src` that crosses a boundary."""
    found = []
    for path in sorted((src / PACKAGE).rglob("*.py")):
        relative = path.relative_to(src)
        package = list(relative.parts[:-1])
        layer = package[1] if len(package) > 1 else ""
        if not layer and path.stem in ALLOWED:
            layer = path.stem
        if layer not in ALLOWED:
            found.append(f"{relative.as_posix()}: unknown layer {layer}")
            continue
        allowed = ALLOWED[layer]
        if allowed is None:
            continue
        for name in imported(ast.parse(path.read_text(encoding="utf-8")), package):
            top, _, rest = name.partition(".")
            target = rest.partition(".")[0]
            own = top == PACKAGE
            if (own and target in ALLOWED and target not in allowed) or (
                not own and top not in sys.stdlib_module_names
            ):
                found.append(f"{relative.as_posix()}: {name}")
    return found


def write(root: Path, name: str, source: str) -> None:
    path = root / PACKAGE / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(source, encoding="utf-8")


def test_import_boundaries() -> None:
    assert list((SRC / PACKAGE).rglob("*.py"))
    assert violations(SRC) == []


@pytest.mark.parametrize(
    ("name", "source"),
    [
        ("domain/leaf.py", "import torch"),
        ("domain/leaf.py", "from biotechnologylab.adapters import local"),
        ("domain/leaf.py", "from biotechnologylab import adapters"),
        ("domain/plant/leaf.py", "from ...adapters import local"),
        ("ports/image.py", "from ..application import measure"),
        ("application/measure.py", "from numpy.typing import NDArray"),
        ("domain.py", "import torch"),
        ("__init__.py", "import torch"),
        ("helpers/tool.py", "import json"),
    ],
)
def test_forbidden_import_is_detected(tmp_path: Path, name: str, source: str) -> None:
    write(tmp_path, name, source)
    assert len(violations(tmp_path)) == 1


@pytest.mark.parametrize(
    ("name", "source"),
    [
        ("domain/leaf.py", "from __future__ import annotations\nimport json\nfrom . import pixel"),
        ("application/measure.py", "from ..domain import leaf\nfrom ..ports import image"),
        ("adapters/local/store.py", "import torch\nfrom biotechnologylab import domain"),
    ],
)
def test_allowed_import_passes(tmp_path: Path, name: str, source: str) -> None:
    write(tmp_path, name, source)
    assert violations(tmp_path) == []
