# Configuration file for the Sphinx documentation builder.
# https://www.sphinx-doc.org/en/master/usage/configuration.html
#
# One site for every Wunjo product:
#   make/     Wunjo Make, the video editor (forked from the Kdenlive Manual)
#   plugins/  Wunjo Plugins, for people who build plugins
#   design/   Wunjo Design, the vector editor

import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.abspath("_ext"))

# -- Project information -----------------------------------------------------

wunjo_version = "3.0.1"

project = "Wunjo Docs"
description = "Documentation for Wunjo Make, Wunjo Plugins and Wunjo Design"
author = "Wunjo contributors, based on the Kdenlive Manual by the KDE community"
copyright = "Wunjo contributors and the KDE community, CC BY-SA 4.0"
version = wunjo_version
release = wunjo_version

# -- General configuration ---------------------------------------------------

extensions = [
    "myst_parser",  # plugins/*.md are copied from the app repository as Markdown
    "wunjo_nav",
    "wunjo_redirects",
    "sphinx.ext.githubpages",  # writes .nojekyll and CNAME (from html_baseurl)
]

templates_path = []
exclude_patterns = [
    "_build",
    "_upstream_ref",
    "_theme",
    "_substitutions.rst",
    "node_modules",
    "tools",
    "resources",
    "requirements.txt",
    "Thumbs.db",
    ".DS_Store",
    ".venv*",
    "README.md",
    "LICENSE.md",
    "package.json",
    "package-lock.json",
]

source_suffix = {".rst": "restructuredtext", ".md": "markdown"}
myst_heading_anchors = 3
root_doc = "index"
# The plugin docs shorten code samples with "…", which the highlighter cannot lex
suppress_warnings = ["misc.highlighting_failure"]
language = "en"

# Icon substitutions shared by every page (|add-subtitle|, |linux|, ...)
rst_epilog = "\n" + (Path(__file__).parent / "_substitutions.rst").read_text(encoding="utf-8")

# -- Options for HTML output -------------------------------------------------

html_theme = "wunjo"
html_theme_path = ["_theme"]
html_theme_options = {
    "repo_url": "https://github.com/wladradchenko/wunjo.wladradchenko.ru",
    "issues_url": "https://github.com/wladradchenko/wunjo.wladradchenko.ru/issues/new/choose",
    "docs_repo_url": "https://github.com/wladradchenko/docs.wunjo.online",
    "upstream_docs_url": "https://github.com/KDE/documentation-docs-kdenlive-org",
    "site_url": "https://wunjo.online",
}

html_title = "Wunjo Docs"
html_short_title = "Wunjo Docs"
html_baseurl = "https://docs.wunjo.online/"
html_static_path = ["_static"]
html_favicon = "_static/logo.png"
html_last_updated_fmt = "%b %d, %Y"
html_copy_source = False
html_show_sourcelink = False
html_show_sphinx = False
html_permalinks_icon = "#"
