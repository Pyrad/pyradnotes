# Configuration file for the Sphinx documentation builder.
# https://www.sphinx-doc.org/en/master/usage/configuration.html
#
# Dependencies are declared in requirements.txt (local / CI) and
# .readthedocs.yaml (Read the Docs). The 2021-2023 build history, including
# the old Read-the-Docs workarounds and MathJax notes, is preserved in
# Notes/ReadTheDoc.md.

# -- Project information -----------------------------------------------------

project = "A Tour of Life (Pyrad's Notes)"
copyright = "2021-2026, Pyrad"
author = "Pyrad"
release = "2026.11"

# -- General configuration ---------------------------------------------------

# Sphinx loads extensions by name. Do NOT import them at module level, or
# `make html` will fail on any machine that has not installed them yet.
extensions = [
    "myst_parser",            # Markdown (.md) sources
    "sphinx.ext.mathjax",     # LaTeX math rendering
    "sphinxcontrib.mermaid",  # mermaid diagrams
]

# source/pyextensions is a 2023 snapshot of third-party packages that used to
# be vendored for an old ReadTheDocs Python 3.7 environment. The directory is
# kept in the repository for reference / rollback, but must not be imported
# or published as documentation pages.
exclude_patterns = ["pyextensions", "pyextensions/**"]

# -- MyST (Markdown) ---------------------------------------------------------

myst_enable_extensions = ["dollarmath"]
myst_dmath_double_inline = True
# Render ```mermaid fenced blocks as mermaid directives.
myst_fence_as_directive = ["mermaid"]

# -- HTML output -------------------------------------------------------------

html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]

# MathJax 3.2.2 is vendored under _static/es5 (upstream: MathJax 3.2.2 zip).
# Keeping the local copy makes formulas render without a CDN.
mathjax_path = "es5/tex-chtml.js"

# -- LaTeX / PDF output ------------------------------------------------------

# xeCJK and \setCJKmainfont in the preamble require XeLaTeX.
# Without this, Sphinx falls back to pdflatex and PDF builds fail.
latex_engine = "xelatex"

latex_elements = {
    "papersize": "a4paper",
    "pointsize": "12pt",
    "classoptions": ",oneside",
    "babel": "",
    "inputenc": "",
    "utf8extra": "",
    "preamble": r"""
\usepackage{xeCJK}
\usepackage{indentfirst}
\setlength{\parindent}{2em}
\setCJKmainfont{WenQuanYi Micro Hei}
\setCJKmonofont[Scale=0.9]{WenQuanYi Micro Hei Mono}
\setCJKfamilyfont{song}{WenQuanYi Micro Hei}
\setCJKfamilyfont{sf}{WenQuanYi Micro Hei}
\XeTeXlinebreaklocale "zh"
\XeTeXlinebreakskip = 0pt plus 1pt
""",
}
