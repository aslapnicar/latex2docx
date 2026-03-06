"""Command-line interface for the template_creator package."""

from __future__ import annotations

from pathlib import Path

from .template_creator import create_template


def main(base: Path | None = None, *, extension: str = ".docx") -> None:
    """Entry point that creates templates using rules files.

    Parameters
    ----------
    base : Path | None
        Project root (used by tests).  Defaults to one level above this file.
    extension : str
        File extension to use for generated templates (".docx" or ".dotx").
    """
    if base is None:
        base = Path(__file__).parent.parent

    rules_dir = base / "data" / "templates"
    output_dir = base / "dist"
    output_dir.mkdir(exist_ok=True)

    for rules_file in rules_dir.glob("*.yaml"):
        name = rules_file.stem
        out_file = output_dir / f"{name}{extension}"
        print(f"creating template from {rules_file} -> {out_file}")
        create_template(rules_file, out_file)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Generate Word templates from YAML rules."
    )
    parser.add_argument(
        "--extension",
        choices=[".docx", ".dotx"],
        default=".docx",
        help="file extension to use for generated templates",
    )
    args = parser.parse_args()

    main(extension=args.extension)
