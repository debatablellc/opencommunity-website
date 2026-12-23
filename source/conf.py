project = 'OpenCommunity'
copyright = '2026, OpenCommunity Project'
author = 'Mercature'
release = '1.0'

extensions = [
    'myst_parser',
    'sphinx.ext.autosectionlabel',
    'sphinx_design',
    'sphinxcontrib.mermaid',
]

myst_enable_extensions = [
    'colon_fence',
    'deflist',
    'attrs_inline',
    'tasklist',
]

myst_heading_anchors = 4
autosectionlabel_prefix_document = True

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

html_theme = 'furo'
html_static_path = ['_static']
html_title = 'OpenCommunity · Documentation'
html_js_files = ['fix-pdf-link.js']
html_css_files = ['oc-custom.css', 'custom.css']

html_theme_options = {
    "light_css_variables": {
        "color-brand-primary": "#10b981",
        "color-brand-content": "#047857",
        "color-admonition-background": "rgba(16, 185, 129, 0.05)",
        "font-stack": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif",
        "font-stack--monospace": "'JetBrains Mono', 'Fira Code', 'Cascadia Code', monospace",
    },
    "dark_css_variables": {
        "color-brand-primary": "#34d399",
        "color-brand-content": "#6ee7b7",
        "color-background-primary": "#0f1117",
        "color-background-secondary": "#161b22",
    },
    "footer_icons": [
        {
            "name": "Mercature",
            "url": "https://mercature.net",
            "html": "<span style='font-size:0.8rem;opacity:0.7'>A Mercature Product</span>",
            "class": "",
        },
    ],
    "announcement": (
        'OpenCommunity — civic intelligence for your community &nbsp;|&nbsp;'
        '<a href="OpenCommunity-Documentation.pdf"'
        ' style="color:inherit;text-decoration:underline;font-weight:600;">Download PDF</a>'
        ' &nbsp;|&nbsp;'
        '<a href="https://github.com/debatablellc/opencommunity-scrapers"'
        ' style="color:inherit;text-decoration:underline;">GitHub</a>'
        ' &nbsp;|&nbsp;'
        '<a href="https://opencommunityproject.org"'
        ' style="color:inherit;text-decoration:underline;">opencommunityproject.org</a>'
    ),
    "sidebar_hide_name": False,
    "navigation_with_keys": True,
}

mermaid_version = "10.6.1"
mermaid_d3_zoom = True
mermaid_cmd = '/root/.nvm/versions/node/v22.22.2/bin/mmdc'
mermaid_params = ['--backgroundColor', 'white', '--puppeteerConfigFile', '/root/.puppeteer-config.json']

latex_engine = 'xelatex'
latex_documents = [
    ('index', 'OpenCommunity.tex', 'OpenCommunity',
     'OpenCommunity Project', 'manual'),
]
latex_domain_indices = False   # suppress Python Module Index
latex_show_pagerefs = False
latex_show_urls = 'footnote'

latex_elements = {
    'papersize': 'letterpaper',
    'pointsize': '11pt',
    'extraclassoptions': 'openany,oneside',
    'figure_align': 'htbp',
    'sphinxsetup': (
        'TitleColor={rgb}{0.086,0.635,0.290},'
        'InnerLinkColor={rgb}{0.086,0.635,0.290},'
        'OuterLinkColor={rgb}{0.051,0.502,0.224},'
        'VerbatimColor={rgb}{0.973,0.992,0.976},'
        'VerbatimBorderColor={rgb}{0.086,0.635,0.290},'
        'verbatimwithframe=true,'
        'verbatimhintsturnover=false,'
        'hmargin={1.1in,1.0in},'
        'vmargin={1.1in,1.0in},'
    ),
    'preamble': r'''
\usepackage{xcolor}
\definecolor{brandgreen}{HTML}{16A34A}
\definecolor{darkgreen}{HTML}{15803D}
\definecolor{lightgreen}{HTML}{F0FDF4}
\definecolor{mygray}{HTML}{6B7280}

% Hyperlinks
\hypersetup{
    colorlinks=true,
    linkcolor=brandgreen,
    urlcolor=darkgreen,
    citecolor=brandgreen,
    pdfauthor={OpenCommunity Project},
    pdftitle={OpenCommunity — Civic Intelligence Documentation},
    pdfsubject={Ask questions about what your local government is doing.},
    pdfkeywords={civic intelligence, government meetings, local government, open data},
}

% Typography
\usepackage{microtype}
\usepackage{float}
\usepackage{parskip}
\setlength{\parskip}{6pt plus 1pt minus 1pt}

% Keep floats within their section — no figure bleeds past a \section boundary
\usepackage[section]{placeins}

% Figures at 74% width so screenshots share a page with their surrounding text
\setkeys{Gin}{width=0.74\linewidth,keepaspectratio}

% Chapter styling — green number, black title
\usepackage{titlesec}
\titleformat{\chapter}[display]
  {\normalfont\Large\bfseries}
  {\color{brandgreen}\MakeUppercase{\chaptertitlename}\ \color{brandgreen}\thechapter}
  {8pt}
  {\huge\color{black}}
\titlespacing*{\chapter}{0pt}{20pt}{16pt}

% Section styling — colored
\titleformat{\section}
  {\normalfont\large\bfseries\color{darkgreen}}
  {\thesection}{0.75em}{}
\titlespacing*{\section}{0pt}{14pt}{4pt}

% Subsection
\titleformat{\subsection}
  {\normalfont\normalsize\bfseries\color{mygray}}
  {\thesubsection}{0.6em}{}
\titlespacing*{\subsection}{0pt}{10pt}{2pt}

% Custom title page
\makeatletter
\renewcommand{\sphinxmaketitle}{%
  \begin{titlepage}
    \centering
    \vspace*{2.5cm}
    {\color{brandgreen}\rule{\linewidth}{3pt}}\par
    \vspace{1.2cm}
    {\fontsize{42}{48}\selectfont\bfseries OpenCommunity\par}
    \vspace{0.6cm}
    {\Large\color{mygray} Civic Intelligence Documentation\par}
    \vspace{0.9cm}
    {\color{brandgreen}\rule{\linewidth}{1pt}}\par
    \vspace{1.4cm}
    {\normalsize
      Ask questions about what your local government is doing.\par
      \vspace{0.3cm}
      Get real answers, backed by primary sources.\par
    }
    \vfill
    {\small\color{mygray}
      opencommunityproject.org\quad·\quad
      github.com/debatablellc/opencommunity-scrapers\par
      \vspace{0.4cm}
      MIT License\par
    }
    \vspace{1.5cm}
  \end{titlepage}
  \cleardoublepage
}
\makeatother

% Section number depth
\setcounter{secnumdepth}{1}

% Better table rules
\usepackage{booktabs}
\setlength{\heavyrulewidth}{0.08em}
\setlength{\lightrulewidth}{0.04em}
''',
    # Drop the default Sphinx title page machinery — we handle it above
    'maketitle': r'\sphinxmaketitle',
}

import re
_EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U00002600-\U000027BF"
    "\U0001FA00-\U0001FA9F"
    "\U00002700-\U000027BF"
    "\U0001F1E0-\U0001F1FF"
    "\U0000FE00-\U0000FE0F"
    "‍"
    "⃣"
    "]+", flags=re.UNICODE
)

def _strip_emoji_latex(app, doctree, docname):
    if app.builder.name != 'latex':
        return
    from docutils import nodes
    for node in doctree.traverse(nodes.Text):
        original = node.astext()
        cleaned = _EMOJI_RE.sub('', original)
        if cleaned != original:
            node.parent.replace(node, nodes.Text(cleaned))

def _mermaid_latex_figure(self, node):
    from sphinxcontrib.mermaid import render_mm, MermaidError
    from docutils import nodes as docnodes
    try:
        fname, outfn = render_mm(self, node["code"], node["options"], "pdf", "mermaid")
    except MermaidError as exc:
        import logging
        logging.getLogger('sphinxcontrib.mermaid').warning(str(exc))
        raise docnodes.SkipNode
    if fname is not None:
        self.body.append(
            '\n\\begin{figure}[htbp]\\centering\n'
            '\\sphinxincludegraphics{%s}\n'
            '\\end{figure}\n' % fname
        )
    raise docnodes.SkipNode

def setup(app):
    app.connect('doctree-resolved', _strip_emoji_latex)
    try:
        from sphinxcontrib.mermaid import mermaid as MermaidNode
        app.add_node(MermaidNode, override=True, latex=(_mermaid_latex_figure, None))
    except (ImportError, AttributeError):
        pass

source_suffix = {
    '.rst': 'restructuredtext',
    '.md': 'markdown',
}
