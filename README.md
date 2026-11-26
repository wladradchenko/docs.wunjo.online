# Wunjo Docs

Source of [docs.wunjo.online](https://docs.wunjo.online): documentation for
**Wunjo Make** (the video editor), **Wunjo Plugins** (building plugins) and
**Wunjo Design** (the vector editor).

The Wunjo Make manual is a modified version of the
[Kdenlive Manual](https://github.com/KDE/documentation-docs-kdenlive-org) by the
KDE community, because Wunjo Make is a fork of Kdenlive. See [LICENSE.md](LICENSE.md).

## Layout

| Path | What |
|---|---|
| `index.rst` | Site home (product cards) |
| `make/` | Wunjo Make manual, forked from the Kdenlive Manual |
| `plugins/` | Plugin developer docs. `*.md` are **generated** from the app repository |
| `design/` | Wunjo Design user guide and screenshots |
| `_theme/wunjo/` | Sphinx theme: `layout.html` + Tailwind (`src.css` → `static/wunjo.css`) |
| `_ext/wunjo_nav.py` | Breadcrumbs, "Articles in this section", related articles |
| `_ext/wunjo_redirects.py` | Static pages for the app's `effect_link/<id>` and `transition_link/<id>` links |
| `_ext/redirects.json` | Those links' targets, imported from upstream's `404handler.php` |
| `404.rst` | Page GitHub Pages serves for missing paths; also resolves old links |
| `tools/sync_from_app.py` | Copies plugin docs and the changelog from the app repository |
| `resources/labeling/` | Source drawings for the annotated screenshots |

## Build

Needs Python 3.10+ and Node 18+.

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
npm install
make html      # → _build/html
make serve     # build and open http://127.0.0.1:8765
```

After changing plugin docs or `CHANGELOG.json` in the app repository
(checked out next to this one):

```bash
make sync
```

## Deploy

Every push to `main` builds the site and publishes it to GitHub Pages
(`.github/workflows/pages.yml`). The custom domain comes from `html_baseurl` in
`conf.py`, which writes the `CNAME` file. One-time setup:

1. Repository **Settings → Pages → Source: GitHub Actions**.
2. At the DNS provider: `CNAME docs → wladradchenko.github.io`.
3. Back in **Settings → Pages**, enter `docs.wunjo.online` and enable **Enforce HTTPS**.

## Pulling updates from the Kdenlive Manual

Upstream keeps improving pages the two editors share. To bring a page over, diff
it against `make/<same path>` and port the change by hand, keeping the Wunjo
naming (`Kdenlive` → `Wunjo`, `.kdenlive` → `.wmproj`, `kdenliverc` → `wunjorc`)
and the `/make/` prefix on absolute links.
