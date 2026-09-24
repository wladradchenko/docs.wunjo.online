"""Static redirect pages for the short links Wunjo Make opens.

The effects list links each asset to https://docs.wunjo.online/make/effect_link/<id>
(transition_link for compositions). Upstream resolved these with a PHP 404
handler; GitHub Pages only serves files, so every rule in redirects.json becomes
<outdir>/make/<kind>/<id>/index.html. The same pages are written at the site
root for builds released before the docs moved under /make/.

404.html (see 404.rst) loads wj-redirects.json and handles what the static pages
cannot: ids that only match a rule by prefix, and old paths without /make/.
"""
import html
import json
from pathlib import Path

STUB = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Redirecting…</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{canonical}">
<meta http-equiv="refresh" content="0; url={target}">
<script>location.replace({target_js} + location.hash);</script>
</head><body><p>Redirecting to <a href="{target}">{target}</a>…</p></body></html>
"""


def load_rules():
    return json.loads((Path(__file__).parent / "redirects.json").read_text(encoding="utf-8"))


def on_build_finished(app, exception):
    if exception or app.builder.format != "html":
        return
    out = Path(app.outdir)
    base = app.config.html_baseurl.rstrip("/")
    rules = load_rules()
    for key, target in rules.items():
        path = "/make/" + target
        page = STUB.format(canonical=html.escape(base + path), target=html.escape(path),
                           target_js=json.dumps(path))
        for prefix in ("make", ""):
            dest = out / prefix / key / "index.html"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(page, encoding="utf-8")
    (out / "wj-redirects.json").write_text(json.dumps(rules, separators=(",", ":")), encoding="utf-8")


def setup(app):
    app.connect("build-finished", on_build_finished)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
