#!/usr/bin/env python3
"""Build m3sys.org pages from build/base.html + build/pages/* fragments.

One base template owns the head, shared CSS, header/nav and footer.
Each page contributes only: title/description/path (pages.json),
a content fragment, and optional head/body extras.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
B = ROOT / "build"


def main():
    chrome = json.loads((B / "_chrome.json").read_text())
    base = (B / "base.html").read_text()
    manifest = json.loads((B / "pages.json").read_text())
    for slug, meta in manifest.items():
        pages = B / "pages"
        content = (pages / f"{slug}.content.html").read_text().strip()
        head_f = pages / f"{slug}.head.html"
        head_extra = head_f.read_text().strip() if head_f.exists() else ""
        post_f = pages / f"{slug}.post.html"
        post = post_f.read_text().strip() if post_f.exists() else ""
        body_f = pages / f"{slug}.body.html"
        body_extra = body_f.read_text().strip() if body_f.exists() else ""
        header = chrome["header"]
        if meta.get("nav"):
            needle = f'data-nav="{meta["nav"]}"'
            assert needle in header, f"nav needle missing for {slug}"
            header = header.replace(needle, needle + ' aria-current="page"', 1)
        html = (
            base.replace("{{TITLE}}", meta["title"])
            .replace("{{DESCRIPTION}}", meta["description"])
            .replace("{{PATH}}", meta["path"])
            .replace("{{SHARED_STYLE}}", chrome["style"])
            .replace("{{HEAD_EXTRA}}", head_extra)
            .replace("{{HEADER}}", header)
            .replace("{{CONTENT}}", content)
            .replace("{{POST_MAIN}}", post)
            .replace("{{FOOTER}}", chrome["footer"])
            .replace("{{ROUTER}}", chrome["router"])
            .replace("{{BODY_EXTRA}}", body_extra)
        )
        assert "{{" not in html, f"unfilled slot in {slug}"
        (ROOT / meta["out"]).write_text(html)
        print("built", meta["out"])


if __name__ == "__main__":
    main()
