"""Compare clean Stack and Blowfish builds: python3 scripts/check-theme-migration.py OLD NEW."""

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
import xml.etree.ElementTree as ET


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.canonical = None
        self.redirect = None
        self.giscus = {}
        self.admonitions = []
        self._container_depth = 0
        self._open_admonitions = []
        self.images = []
        self.image_attrs = []
        self.featured = []
        self.anchors = set()
        self.ids = set()
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("div", "details"):
            self._container_depth += 1
            if "admonition" in attrs.get("class", "").split():
                block = {"depth": self._container_depth, "type": attrs.get("data-type"), "text": []}
                self.admonitions.append(block)
                self._open_admonitions.append(block)
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = attrs["href"]
        if tag == "meta" and attrs.get("http-equiv", "").lower() == "refresh":
            self.redirect = attrs["content"].split("url=", 1)[-1]
        if tag == "img":
            self.image_attrs.append(attrs)
            self.images.append(attrs.get("src", ""))
            if attrs.get("role") == "presentation":
                self.featured.append(attrs.get("src", ""))
        if tag == "script" and attrs.get("src") == "https://giscus.app/client.js":
            self.giscus = attrs
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6") and "id" in attrs:
            self.anchors.add(attrs["id"])
        if attrs.get("id", "").isdigit():
            self.anchors.add(attrs["id"])

    def handle_endtag(self, tag):
        if tag in ("div", "details"):
            if self._open_admonitions and self._open_admonitions[-1]["depth"] == self._container_depth:
                self._open_admonitions.pop()
            self._container_depth -= 1

    def handle_data(self, data):
        for block in self._open_admonitions:
            block["text"].append(data)


old, new = map(Path, sys.argv[1:])
endpoints = [p.relative_to(old) for p in old.rglob("*") if p.suffix in (".html", ".xml", ".json")]
assert endpoints, "The baseline build is empty"
missing = [str(p) for p in endpoints if not (new / p).is_file()]
assert not missing, f"Missing endpoints: {missing}"
for path in endpoints:
    if path.suffix == ".html":
        before, after = Page(old / path), Page(new / path)
        assert before.canonical == after.canonical, f"Canonical changed: {path}"
        assert before.redirect == after.redirect, f"Redirect changed: {path}"
        assert before.anchors <= after.ids, f"Heading/archive anchors removed: {path}"
    elif path.suffix == ".xml":
        before, after = ET.parse(old / path), ET.parse(new / path)
        for tag in ("{http://www.sitemaps.org/schemas/sitemap/0.9}loc", "guid"):
            expected = {node.text for node in before.iter(tag)}
            actual = {node.text for node in after.iter(tag)}
            assert expected == actual, f"Sitemap/feed URLs changed: {path}"

for page, image in {
    "my-blue-napoli": "book",
    "photography-with-smartphone": "feature2",
    "simple-software": "book",
    "if-you-cannot-explain": "einstein",
    "더욱-오늘을-의미있게-살자": "flying_bg",
}.items():
    rendered = Page(new / page / "index.html")
    assert {"hero-background", "background-image", "background-canvas", "reading-progress"} <= rendered.ids, f"Background layout missing: {page}"
    assert any(image in url for url in rendered.featured), f"Front matter image missing: {page}"
    assert any(image in url for url in Page(new / "archives/index.html").images), f"Thumbnail missing: {page}"
    for url in rendered.images:
        parsed = urlsplit(urljoin(f"https://interp.blog/{page}/", url))
        if not parsed.netloc or parsed.netloc == "interp.blog":
            assert (new / unquote(parsed.path).lstrip("/")).is_file(), f"Image missing: {url}"

css = "".join(p.read_text() for p in (new / "css").glob("*.css"))
thumbnails = Page(new / "archives/index.html").image_attrs
for slug, offset in {
    "my-blue-napoli": "20%",
    "tell-me-in-a-polite-way": "85%",
    "entering-meditation": "65%",
    "save-half-your-paycheck": "30%",
}.items():
    expected = f"object-position:center{offset}"
    hero = next(img for img in Page(new / slug / "index.html").image_attrs if img.get("id") == "background-image")
    assert hero.get("style", "").replace(" ", "").rstrip(";") == expected, f"Hero image_y missing: {slug}"
    thumbnail = next(img for img in thumbnails if f"/{slug}/" in img["src"])
    assert thumbnail.get("style", "").replace(" ", "").rstrip(";") == expected, f"Thumbnail image_y missing: {slug}"
assert re.search(r"--font-sans:[^;}]*Paperozi[^;}]*sans-serif", css)
assert len(re.findall(r"@font-face\s*\{[^}]*font-family:[^;]*Paperozi", css, re.I)) == 9
giscus = Page(new / "my-blue-napoli/index.html").giscus
assert giscus.get("data-repo") == "1nterp/1nterp.github.io"
assert giscus.get("data-category-id") == "MDE4OkRpc2N1c3Npb25DYXRlZ29yeTMyMjU4Mjgx"
assert giscus.get("data-mapping") == "pathname"
assert json.loads((new / "index.json").read_text()), "Empty Blowfish search index"
assert json.loads((new / "search/index.json").read_text()), "Empty legacy search index"
assert "background-canvas" in Page(new / "index.html").ids
assert "<animate" in (new / "images/site-background.svg").read_text(), "Animated wave background missing"
assert any("logo" in img.get("class", "").split() and img["src"] == "/android-chrome-192x192.png" for img in Page(new / "index.html").image_attrs)
assert any(block["type"] == "tip" and "📚" in "".join(block["text"]) and "도서 정보" in "".join(block["text"]) for block in Page(new / "save-half-your-paycheck/index.html").admonitions)
assert any(block["type"] == "note" and "❗" in "".join(block["text"]) and "스포일러" in "".join(block["text"]) for block in Page(new / "my-life-best-5-movies/index.html").admonitions)
assert not any(re.search(r"\{\{[<%]\s*/?callout\b", p.read_text()) for p in (Path(__file__).resolve().parents[1] / "content").rglob("*.md"))
print(f"Verified {len(endpoints)} existing endpoints, canonicals, redirects, anchors, sitemap/feed URLs, images, font, and search.")
