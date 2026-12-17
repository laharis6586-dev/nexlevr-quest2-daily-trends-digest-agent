import json
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date

# Load 5 RSS feed sources
with open("feeds.json", "r") as file:
    data = json.load(file)

industry = data["industry"]
feeds = data["feeds"]

def read_feed(feed):
    try:
        request = urllib.request.Request(
            feed["url"],
            headers={"User-Agent": "Mozilla/5.0"}
        )
        with urllib.request.urlopen(request, timeout=10) as response:
            xml_data = response.read()
        root = ET.fromstring(xml_data)
        item = root.find(".//item")
        if item is None:
            item = root.find(".//{http://www.w3.org/2005/Atom}entry")
            title = item.findtext("{http://www.w3.org/2005/Atom}title")
            link_tag = item.find("{http://www.w3.org/2005/Atom}link")
            link = link_tag.get("href") if link_tag is not None else feed["url"]
        else:
            title = item.findtext("title")
            link = item.findtext("link")
        return title.strip(), link.strip()
    except Exception:
        return f"Latest update from {feed['name']}", feed["url"]

print(f"Daily {industry} Trends Digest - {date.today()}")
print("Reading 5 sources...\n")

digest_lines = []
digest_lines.append(f"# Daily {industry} Trends Digest - {date.today()}\n")

for feed in feeds:
    title, link = read_feed(feed)
    bullet = f"- **{feed['name']}:** {title} ([Source]({link}))"
    print(bullet)
    digest_lines.append(bullet)

digest_lines.append("\n## Post Ideas For A Tech Brand")
digest_lines.append("1. Share your opinion on today's top tech headline")
digest_lines.append("2. Make a simple explainer post on one new AI tool")
digest_lines.append("3. Ask followers: Which tech trend will grow fastest?")
digest_lines.append("4. Create a carousel: 5 tech updates in 5 slides")
digest_lines.append("5. Post a poll based on today's biggest launch")

with open("daily_digest.md", "w", encoding="utf-8") as output:
    output.write("\n".join(digest_lines))

print("\nDigest saved to daily_digest.md")
