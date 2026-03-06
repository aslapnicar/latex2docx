"""Top-level package for latex2docx.

This project provides a simple command-line tool for converting LaTeX
source files into Microsoft Word (.docx) documents by leveraging pandoc.
"""

__version__ = "0.1.0"

from .converter import convert

__all__ = ["convert"]
