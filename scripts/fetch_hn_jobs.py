#!/usr/bin/env python3
"""Fetch the newest Hacker News job posts using the public Firebase API."""
import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

BASE = "https://hacker-news.firebaseio.com/v0"
LIMIT = 15

def get_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": "SUPERGENIC-HN-Jobs/1.0"})
    with urllib.request.urlopen(request, timeout=25) as response:
        return json.load(response)

def main():
    ids = get_json(f"{BASE}/jobstories.json")[:LIMIT]
    jobs = []
    for item_id in ids:
        try:
            item = get_json(f"{BASE}/item/{item_id}.json")
            if item:
                jobs.append({
                    "id": item.get("id"),
                    "title": item.get("title", ""),
                    "url": item.get("url") or f"https://news.ycombinator.com/item?id={item_id}",
                    "posted_at_utc": datetime.fromtimestamp(item.get("time", 0), timezone.utc).isoformat(),
                    "by": item.get("by", ""),
                    "source": "Hacker News"
                })
        except Exception as exc:
            print(f"Skipping {item_id}: {exc}")
    output = Path("data/hn_jobs.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({
        "source": "Hacker News Firebase API",
        "updated_at_utc": datetime.now(timezone.utc).isoformat(),
        "count": len(jobs),
        "jobs": jobs
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {len(jobs)} jobs to {output}")

if __name__ == "__main__":
    main()
