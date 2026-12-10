# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

import os
import sys

sys.path.insert(0, os.path.abspath("../.."))
# sys.path.append(os.path.abspath("./ext"))
sys.setrecursionlimit(1500)

import adibench  # isort:skip


project = "pyadi-bench"
copyright = "2024, Travis Collins, PhD"
author = "Travis Collins, PhD"
release = "v0.0.1"
version = release

html_title = f"pyadi-bench {version}"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.coverage",
    "sphinx.ext.githubpages",
    "myst_parser",
    "sphinxcontrib.mermaid",
    "sphinx_remove_toctrees",
    "sphinx_click",
    "adi_doctools",
]

templates_path = ["_templates"]
exclude_patterns = []

remove_from_toctrees = ["instruments/adibench.common.rst"]
# Keysight blocks curl requests
linkcheck_ignore = [r"https://www.keysight.com/.*", r"https://keysight.com/.*"]

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

needs_extensions = {"adi_doctools": "0.4.21"}

html_theme = "cosmic"
html_static_path = ["_static"]
html_css_files = ["css/style.css"]
html_favicon = "_static/favicon.svg"
html_theme_options = {
    "light_logo": "pyadi-bench-logo.svg",
    "dark_logo": "pyadi-bench-logo-dark.svg",
}
