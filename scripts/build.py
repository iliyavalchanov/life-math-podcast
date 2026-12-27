#!/usr/bin/env python3
"""Check feed.xml against the files in this folder, then write index.html from it."""
import html
import re
import sys
from email.utils import parsedate_to_datetime
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://lifemathpodcast.iliya.ai/"
AUDIO = "https://op3.dev/e,pg=7ca7f0cf-7b26-5466-b968-e3f816158059/iliyavalchanov.github.io/life-math-podcast/"
NS = {
    "itunes": "http://www.itunes.com/dtds/podcast-1.0.dtd",
    "podcast": "https://podcastindex.org/namespace/1.0",
}
APPLE = "https://podcasts.apple.com/podcast/id1564563239"
SPOTIFY = "https://open.spotify.com/show/4BJK46qEt2UC4DFhkAvYlO"

channel = ET.parse(ROOT / "feed.xml").getroot().find("channel")
problems = []


def local(url, base=BASE):
    if not url.startswith(base):
        problems.append(f"not on {base}: {url}")
        return url
    path = url[len(base):]
    if not (ROOT / path).is_file():
        problems.append(f"missing file: {path}")
    return path


cards = []
guids = set()
for item in channel.findall("item"):
    title = item.findtext("title")
    number = re.match(r"#(\d+)", title)[1]
    enclosure = item.find("enclosure")
    audio = local(enclosure.get("url"), AUDIO)
    if (ROOT / audio).is_file() and (ROOT / audio).stat().st_size != int(enclosure.get("length")):
        problems.append(f"wrong length: {audio} is {(ROOT / audio).stat().st_size}")
    guid = item.findtext("guid")
    if guid in guids:
        problems.append(f"duplicate guid: {guid}")
    guids.add(guid)
    image = local(item.find("itunes:image", NS).get("href"))
    transcripts = [local(t.get("url")) for t in item.findall("podcast:transcript", NS)]
    transcript = next((t for t in transcripts if t.endswith(".html")), None)
    minutes = max(1, round(int(item.findtext("itunes:duration", namespaces=NS)) / 60))
    date = parsedate_to_datetime(item.findtext("pubDate"))
    link = f'<p><a href="{transcript}">Read the transcript</a></p>' if transcript else ""
    cards.append(f"""<article id="{number}">
<img src="{image}" alt="" width="120" height="120" loading="lazy">
<div>
<h2><a href="#{number}">{html.escape(title)}</a></h2>
<p class="meta">{date.day} {date:%b %Y} · {minutes} min</p>
<audio controls preload="none" src="{html.escape(enclosure.get("url"))}" aria-label="{html.escape(title)}"></audio>
<details><summary>Show notes</summary>{item.findtext("description")}{link}</details>
</div>
</article>""")

local(channel.find("itunes:image", NS).get("href"))
if problems:
    sys.exit("\n".join(problems))

name = html.escape(channel.findtext("title"))
(ROOT / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{name}</title>
<meta name="description" content="Life Math, a podcast by Iskren Vankov and Iliya Valchanov. All episodes.">
<link rel="canonical" href="{BASE}">
<link rel="icon" href="images/cover.jpg">
<link rel="alternate" type="application/rss+xml" title="{name}" href="feed.xml">
<meta property="og:title" content="{name}">
<meta property="og:image" content="{BASE}images/cover.jpg">
<meta property="og:url" content="{BASE}">
<style>
:root {{ color-scheme: light dark; --bg: #fff; --fg: #191919; --soft: #666; --line: #e4e4e4; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg: #161616; --fg: #eee; --soft: #a5a5a5; --line: #333; }} }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--bg); color: var(--fg); font: 17px/1.55 system-ui, sans-serif; }}
main {{ max-width: 760px; margin: 0 auto; padding: 48px 20px 80px; }}
a {{ color: inherit; text-underline-offset: 3px; }}
header, article {{ display: flex; gap: 24px; }}
header {{ align-items: center; margin-bottom: 40px; }}
img {{ border-radius: 8px; flex: none; object-fit: cover; }}
h1 {{ font-size: 36px; line-height: 1.15; margin: 0 0 8px; }}
h2 {{ font-size: 20px; line-height: 1.3; margin: 0; }}
h2 a {{ text-decoration: none; }}
header p {{ margin: 0 0 12px; }}
nav {{ display: flex; flex-wrap: wrap; gap: 6px 18px; }}
article {{ border-top: 1px solid var(--line); padding: 28px 0; scroll-margin-top: 12px; }}
article > div {{ flex: 1; min-width: 0; }}
.meta {{ color: var(--soft); font-size: 15px; margin: 4px 0 12px; }}
audio {{ width: 100%; }}
details {{ margin-top: 10px; overflow-wrap: anywhere; }}
summary {{ cursor: pointer; color: var(--soft); }}
@media (max-width: 560px) {{
  header {{ align-items: flex-start; flex-direction: column; }}
  article {{ gap: 14px; }}
  article img {{ width: 64px; height: 64px; }}
}}
</style>
</head>
<body>
<main>
<header>
<img src="images/cover.jpg" alt="Life Math cover" width="180" height="180">
<div>
<h1>{name}</h1>
<p>A podcast indescribably tangled, unnecessarily complex, so bad that it's good. Hosts: Iskren Vankov and Iliya Valchanov.</p>
<nav aria-label="Listen">
<a href="{APPLE}">Apple Podcasts</a>
<a href="{SPOTIFY}">Spotify</a>
<a href="feed.xml">RSS feed</a>
<a href="https://lifemathpodcast.substack.com">Email list</a>
</nav>
</div>
</header>
{chr(10).join(cards)}
</main>
</body>
</html>
""", encoding="utf-8")
print(f"index.html written, {len(cards)} episodes")
