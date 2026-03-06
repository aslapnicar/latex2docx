"""Core template creation functionality."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

import yaml # type: ignore
from docx import Document
from docx.shared import Pt


Rules = Dict[str, Dict[str, Any]]


def create_template(rules_path: Path | str, output_path: Path | str) -> None:
    """Create a Word document template based on rules.

    Parameters
    ----------
    rules_path : PathLike
        Path to a YAML file describing styles.
    output_path : PathLike
        Path where the generated `.docx` file will be written. Parent
        directories are created if necessary.
    """
    rules_file = Path(rules_path)
    if not rules_file.exists():
        raise FileNotFoundError(f"rules file not found: {rules_file}")

    with rules_file.open(encoding="utf-8") as fp:
        rules: Rules = yaml.safe_load(fp)

    doc = Document()
    # ensure there is at least one paragraph so styles exist
    doc.add_paragraph("")

    for style_name, props in rules.items():
        style = doc.styles[style_name]
        # ``python-docx`` exposes ``font`` on styles at runtime, but the
        # stubs that ship with the library don't declare it.  silence
        # Pylance with a type ignore or a cast.
        # font = cast(Any, style.font)
        font = style.font  # type: ignore[attr-defined]
        if "font" in props:
            font.name = props["font"]
        if "size" in props:
            font.size = Pt(props["size"])
        if props.get("bold") is True:
            font.bold = True
        if props.get("italic") is True:
            font.italic = True

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out))
