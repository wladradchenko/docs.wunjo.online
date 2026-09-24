#!/usr/bin/env python3
"""Copy the pages whose source of truth lives in the app repository.

- plugins/*.md from wunjo.wladradchenko.ru/plugins (the in-app assistant reads
  the same Markdown). Links to files that are not docs pages (pack.py, the
  reference plugins) are pointed at GitHub.
- make/more_information/whats_new.rst from CHANGELOG.json.

Usage: python tools/sync_from_app.py [path/to/wunjo.wladradchenko.ru]
"""
import json
import re
import sys
from pathlib import Path

REPO_URL = "https://github.com/wladradchenko/wunjo.wladradchenko.ru/blob/main/plugins"

# source (relative to <app repo>/plugins) -> page in plugins/
PAGES = {
    "README.md": "format.md",
    "skills/authoring-guide.md": "authoring-guide.md",
    "skills/examples.md": "examples.md",
    "skills/limitations.md": "limitations.md",
    "skills/legacy-modules-compatibility.md": "legacy-modules-compatibility.md",
}
LINK = re.compile(r"\]\((?!https?://|#)([^)#\s]+)(#[^)]*)?\)")


DOCS = Path(__file__).resolve().parent.parent


def version_key(v):
    return tuple(int(x) if x.isdigit() else 0 for x in re.split(r"[.-]", v))


def rst_escape(text):
    return re.sub(r"([*`|_\\])", r"\\\1", text)


def write_changelog(app):
    history = json.loads((app / "CHANGELOG.json").read_text(encoding="utf-8"))["history"]
    lines = [
        ".. Generated from CHANGELOG.json in the app repository by tools/sync_from_app.py. Do not edit.",
        "",
        ".. meta::",
        "   :description: What changed in each Wunjo Make release",
        "",
        ".. _whats_new:",
        "",
        "##########",
        "What's new",
        "##########",
        "",
        "Changes in each Wunjo Make release, newest first. Wunjo Make is built on",
        "Kdenlive; what changed in the parts of the editor the two share is listed in",
        ":ref:`kdenlive_release_history`.",
        "",
    ]
    for version in sorted(history, key=version_key, reverse=True):
        title = f"Wunjo {version}"
        lines += [title, "=" * len(title), ""]
        lines += [f"* {rst_escape(item)}" for item in history[version]]
        lines.append("")
    out = DOCS / "make" / "more_information" / "whats_new.rst"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"CHANGELOG.json -> {out.relative_to(DOCS)} ({len(history)} releases)")


def main():
    app = Path(sys.argv[1] if len(sys.argv) > 1 else "../wunjo.wladradchenko.ru")
    write_changelog(app)
    root = app / "plugins"
    out = DOCS / "plugins"
    by_source = {Path(src): dst for src, dst in PAGES.items()}
    for src, dst in PAGES.items():
        src_path = Path(src)

        def relink(m):
            target = (src_path.parent / m.group(1))
            target = Path(*[p for p in target.parts if p != "."])
            parts = []
            for p in target.parts:
                if p == ".." and parts:
                    parts.pop()
                else:
                    parts.append(p)
            target = Path(*parts)
            anchor = m.group(2) or ""
            if target in by_source:
                return f"]({by_source[target]}{anchor})"
            return f"]({REPO_URL}/{target.as_posix()}{anchor})"

        text = (root / src).read_text(encoding="utf-8")
        text = LINK.sub(relink, text)
        header = f"<!-- Generated from plugins/{src} in the app repository. Edit it there, then run tools/sync_from_app.py. -->\n\n"
        (out / dst).write_text(header + text, encoding="utf-8")
        print(f"{src} -> plugins/{dst}")


main()
