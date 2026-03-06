"""Command-line interface for latex2docx."""

from __future__ import annotations

import argparse
import subprocess
import sys
from typing import List

from latex2docx.converter import convert



def main(argv: List[str] | None = None) -> int:
    """Entry point used by ``python -m latex2docx`` or the installed script."""

    parser = argparse.ArgumentParser(
        prog="latex2docx",
        description="Convert LaTeX files to Word (.docx) documents using pandoc.",
    )
    parser.add_argument("input", help="Path to the LaTeX source file")
    parser.add_argument("output", help="Path for the generated .docx file")
    parser.add_argument(
        "--reference-doc",
        help="Path to a Word document to use as pandoc reference template",
    )
    parser.add_argument(
        "--pandoc-args",
        nargs=argparse.REMAINDER,
        help="Additional arguments forwarded to the pandoc command",
    )

    args = parser.parse_args(argv)

    try:
        convert(
            args.input,
            args.output,
            pandoc_args=args.pandoc_args,
            reference_doc=args.reference_doc,
        )
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    except subprocess.CalledProcessError as exc:
        print("pandoc failed; see output above for details", file=sys.stderr)
        return exc.returncode

    return 0


if __name__ == "__main__":
    sys.exit(main())
