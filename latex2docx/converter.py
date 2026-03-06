"""Conversion logic for latex2docx.

This module wraps a call to the Pandoc executable, which must be installed
on the system or provided via the `pandoc` Python package.
"""
from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Iterable, Union

PathLike = Union[str, Path]


def convert(
    source: PathLike,
    target: PathLike,
    pandoc_args: Iterable[str] | None = None,
    reference_doc: PathLike | None = None,
) -> None:
    """Convert a LaTeX file to a Word document using pandoc.

    Parameters
    ----------
    source : PathLike
        Path to the input LaTeX file.
    target : PathLike
        Path to the output .docx file. The parent directory will be created
        if it does not already exist.
    pandoc_args : iterable of str, optional
        Additional command line arguments to pass through to pandoc.

    Raises
    ------
    subprocess.CalledProcessError
        If pandoc returns a non-zero exit status.
    """
    src_path = Path(source)
    out_path = Path(target)

    if not src_path.exists():
        # let pandoc report the error normally, but a more friendly message
        raise FileNotFoundError(f"input file does not exist: {src_path}")

    out_path.parent.mkdir(parents=True, exist_ok=True)

    cmd = ["pandoc", str(src_path), "-o", str(out_path)]
    if reference_doc is not None:
        # pandoc expects a path to a Word document that serves as reference
        cmd.extend(["--reference-doc", str(reference_doc)])
    if pandoc_args:
        cmd.extend(pandoc_args)

    try:
        # capture output so we can show it in case of failure
        # assign to ``_`` since we don't need the result object later
        _ = subprocess.run(
            cmd, check=True, capture_output=True, text=True
        )
    except subprocess.CalledProcessError as exc:
        # include stdout/stderr to aid debugging
        msg = (
            f"pandoc command failed (exit {exc.returncode})\n"
            f"cmd: {exc.cmd}\n"
            f"stdout:\n{exc.stdout}\n"
            f"stderr:\n{exc.stderr}"
        )
        raise RuntimeError(msg) from exc
