"""Validate profile-local image references, SVG XML and generated assets."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import re
import xml.etree.ElementTree as ET

class Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in {"img", "source"}:
            self.paths.extend(attrs[k] for k in ("src", "srcset") if k in attrs)

readme = Path("README.md").read_text(encoding="utf-8")
parser = Images()
parser.feed(readme)
paths = parser.paths + re.findall(r"!\[[^\]]*\]\(([^\s)]+)\)", readme)
for path in paths:
    if not urlsplit(path).scheme:
        assert Path(path).is_file(), f"Missing asset: {path}"
for file in Path("assets").rglob("*.svg"):
    ET.parse(file)
assert Path("assets/v3/portrait.webp").read_bytes().startswith(b"RIFF")
print("Profile images and SVG XML validated.")
