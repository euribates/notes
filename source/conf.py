# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Notas'
copyright = '2025, Juan Ignacio Rodríguez de León'
author = 'Juan Ignacio Rodríguez de León'
release = 'MIT NON-IA License (https://github.com/non-ai-licenses/non-ai-licenses/blob/main/LICENSE)'


# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'myst_parser',
    'sphinx_tags',
    'sphinx_copybutton',
    'sphinx_design',
    'sphinxcontrib.mermaid',
    'sphinx.ext.todo',
    'sphinx.ext.graphviz',
    'metapensiero.sphinx.d2',
    'sphinx_immaterial.kbd_keys',
    'metapensiero.sphinx.d2',
    ]


templates_path = ['_templates']
exclude_patterns = []

language = 'es'
master_doc = 'index'

# -- Tags options ------------------------------------------------------------
tags_create_tags = True
tags_page_title = "Etiquetas"
tags_page_header = "Notas con esta etiqueta"
tags_create_badges = True

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_nefertiti'
html_static_path = ['_static']
html_use_index = True
show_related = True

# -- ToDo options ------------------------------------------------------------
todo_include_todos = True
