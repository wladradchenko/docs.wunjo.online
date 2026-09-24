"""Help-center style navigation for the Wunjo theme.

Adds to every page's template context:
  wj_product   the product the page belongs to (make / plugins / design)
  wj_products  every product, for the header switcher
  wj_crumbs    breadcrumbs from the site root to the page's parent
  wj_section   the "In this section" list: the page's children, or its siblings
  wj_related   a few sibling pages for "Related articles"
  wj_updated   date of the last git commit touching the page source
  wj_inherited True for Wunjo Make pages still as they came from the Kdenlive Manual
"""
import subprocess
from functools import lru_cache
from pathlib import Path

PRODUCTS = [
    {"key": "make", "title": "Wunjo Make", "doc": "make/index", "soon": False,
     "blurb": "The video editor: timeline, effects, compositing, rendering and the built-in AI tools."},
    {"key": "plugins", "title": "Wunjo Plugins", "doc": "plugins/index", "soon": False,
     "blurb": "Build, package and publish plugins that add new AI tools to Wunjo."},
    {"key": "design", "title": "Wunjo Design", "doc": "design/index", "soon": True,
     "blurb": "The design editor for layouts, mock-ups and print. Documentation is on its way."},
]


# Wunjo Make pages written for Wunjo rather than carried over from the Kdenlive Manual
WUNJO_PAGES = ("make/index", "make/ai_features/", "make/more_information/whats_new",
               "make/more_information/differences_from_kdenlive",
               "make/more_information/credits_and_license",
               "make/more_information/get_involved")


def _tree(env):
    """Parent and children maps built from the toctrees, cached on the env."""
    cache = getattr(env, "_wj_tree", None)
    if cache is not None and cache[0] == len(env.toctree_includes):
        return cache[1], cache[2]
    children = {doc: [c for c in kids if c in env.titles]
                for doc, kids in env.toctree_includes.items()}
    parent = {}
    for doc, kids in children.items():
        for kid in kids:
            parent.setdefault(kid, doc)
    env._wj_tree = (len(env.toctree_includes), parent, children)
    return parent, children


def _title(env, doc):
    return env.titles[doc].astext() if doc in env.titles else doc


@lru_cache(maxsize=None)
def _git_date(srcdir, path):
    try:
        out = subprocess.check_output(
            ["git", "log", "-1", "--format=%cd", "--date=format:%b %d, %Y", "--", path],
            cwd=srcdir, stderr=subprocess.DEVNULL, text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        out = ""
    return out or None


def on_page_context(app, pagename, templatename, context, doctree):
    env = app.env
    uri = lambda doc: app.builder.get_relative_uri(pagename, doc)  # noqa: E731
    parent, children = _tree(env)

    key = pagename.split("/", 1)[0]
    products = [dict(p, url=uri(p["doc"]), active=(p["key"] == key)) for p in PRODUCTS]
    context["wj_products"] = products
    context["wj_product"] = next((p for p in products if p["active"]), None)

    crumbs, doc = [], parent.get(pagename)
    while doc:
        crumbs.append({"title": "Wunjo Docs" if doc == "index" else _title(env, doc), "url": uri(doc)})
        doc = parent.get(doc)
    context["wj_crumbs"] = list(reversed(crumbs))

    own_kids = children.get(pagename, [])
    if own_kids:
        head, items = pagename, own_kids
    else:
        head = parent.get(pagename)
        items = children.get(head, []) if head else []
    context["wj_section"] = {
        "title": _title(env, head) if head else "",
        "url": uri(head) if head else "",
        "up": ({"title": _title(env, parent[head]), "url": uri(parent[head])}
               if head in parent and parent[head] != "index" else None),
        "items": [{"title": _title(env, d), "url": uri(d), "current": d == pagename} for d in items],
    } if head and head != "index" else None

    siblings = children.get(parent.get(pagename), [])
    if pagename in siblings:
        i = siblings.index(pagename)
        ring = siblings[i + 1:] + siblings[:i]
    else:
        ring = []
    context["wj_related"] = [{"title": _title(env, d), "url": uri(d)} for d in ring[:5]]

    context["wj_inherited"] = pagename.startswith("make/") and not pagename.startswith(WUNJO_PAGES)

    source = env.doc2path(pagename, False)
    context["wj_source"] = str(source)
    context["wj_updated"] = _git_date(str(app.srcdir), str(source))


def setup(app):
    app.connect("html-page-context", on_page_context)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
