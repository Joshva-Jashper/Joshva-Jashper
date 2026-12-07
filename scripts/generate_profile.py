"""Generate a profile panel from public GitHub repository metadata."""
import os
import json
from pathlib import Path
from urllib.request import Request, urlopen
from html import escape

owner = os.environ.get("GITHUB_REPOSITORY_OWNER", "Joshva-Jashper")
repos = [
    ("Real-time-Health-Sentinel", "TestSentry"),
    ("smart-USB-Intruction-detection-System_", "Smart USB"),
    ("banking-ui-api-test-framework", "Payment QA"),
    ("hybrid-test-framework", "Hybrid QA"),
]
token = os.environ.get("GH_TOKEN")
headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-visuals"}
if token:
    headers["Authorization"] = "Bearer " + token
data = []
for repo, label in repos:
    with urlopen(Request(f"https://api.github.com/repos/{owner}/{repo}", headers=headers), timeout=25) as response:
        info = json.load(response)
    data.append((label, int(info["stargazers_count"]), int(info["forks_count"]), info.get("language") or "Mixed"))

parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 210" role="img"><title>Selected public repository statistics</title><style>@media(prefers-reduced-motion:reduce){.motion{display:none}}</style><rect x="1" y="1" width="898" height="208" rx="12" fill="#171414" stroke="#60443b"/><g font-family="monospace"><text x="25" y="32" fill="#ef957e" font-size="14">REPOSITORY SIGNALS / PUBLIC GITHUB DATA</text>']
for i, (label, stars, forks, lang) in enumerate(data):
    x = 25 + i * 220
    parts.append(f'<rect x="{x}" y="52" width="205" height="115" rx="7" fill="#211b19" stroke="#60443b"/><text x="{x+12}" y="79" fill="#f5f3ee" font-size="15">{escape(label)}</text><text x="{x+12}" y="112" fill="#ef957e" font-size="15">{stars} stars / {forks} forks</text><text x="{x+12}" y="142" fill="#b8afa5" font-size="13">{escape(lang)}</text>')
parts.append('<path d="M25 184H875" stroke="#60443b"/><path class="motion" d="M25 184H875" stroke="#ef785d" stroke-dasharray="40 850" stroke-width="2"><animate attributeName="stroke-dashoffset" values="890;0" dur="5s" repeatCount="indefinite"/></path></g></svg>')
out = Path("assets/v3/repo-signals.svg")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text("".join(parts) + "\n", encoding="utf-8")
