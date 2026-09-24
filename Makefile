# Build the site into _build/html.
#   make html     CSS + Sphinx (what CI runs)
#   make serve    build, then serve on http://127.0.0.1:8765
#   make sync     pull plugin docs and the changelog from ../wunjo.wladradchenko.ru

SPHINXBUILD ?= $(if $(wildcard .venv/bin/sphinx-build),.venv/bin/sphinx-build,sphinx-build)
OUT = _build/html

.PHONY: html css sync serve clean

html: css
	$(SPHINXBUILD) -b html -j auto -W --keep-going . $(OUT)
	@# Sphinx skips theme static files it thinks are unchanged; the CSS always is
	cp _theme/wunjo/static/wunjo.css $(OUT)/_static/wunjo.css

css:
	npx tailwindcss -i _theme/wunjo/src.css -o _theme/wunjo/static/wunjo.css --minify

sync:
	python3 tools/sync_from_app.py ../wunjo.wladradchenko.ru

serve: html
	python3 -m http.server 8765 -d $(OUT)

clean:
	rm -rf _build
