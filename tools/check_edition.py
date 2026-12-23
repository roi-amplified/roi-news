#!/usr/bin/env python3
"""Check an ROI News Desk edition before it is pushed.

Usage: python3 tools/check_edition.py editions/2026-12-16-daily.json
Prints each problem and exits with status 1 when there are any. The website runs a shorter version of these checks
and skips editions that fail them.
"""
import json
import re
import sys
from pathlib import Path

TOPICS = ["AI search & SEO", "Paid media", "Social media", "CRM & martech", "Websites & analytics", "Email & automation", "Industry"]
LINK = re.compile(r"\[([^\]]+)\]\((https?://[^\s)]+)\)")
URL = re.compile(r"^https?://[^\s/]+\.[^\s/]+(/\S*)?$")
TWEET = re.compile(r"^https://(x|twitter)\.com/[A-Za-z0-9_]{1,15}/status/\d+$")
VIDEO = re.compile(r"^https://www\.youtube\.com/watch\?v=[A-Za-z0-9_-]{11}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
WORD_RANGE = {"daily": (400, 800), "weekly": (600, 1400)}
# Agencies, consultants and other sellers of marketing services. CLAUDE.md rules them out as sources and embeds,
# because they compete with ROI Amplified. Add domains and X handles here as new ones turn up.
BLOCKED_DOMAINS = {
    "neilpatel.com", "npdigital.com", "webfx.com", "singlegrain.com", "ignitevisibility.com",
    "thriveagency.com", "disruptiveadvertising.com",
}
BLOCKED_X_HANDLES = {"neilpatel", "ericosiu"}


def blocked_domain(url):
    """The blocked domain a URL belongs to, or None."""
    host = re.sub(r"^https?://", "", url).split("/")[0].split(":")[0].lower()
    return next((domain for domain in BLOCKED_DOMAINS if host == domain or host.endswith("." + domain)), None)


def word_count(text):
    return len(LINK.sub(r"\1", text).split())


def check_sections(edition, editions_dir, problems):
    sources = edition.get("sources") or []
    words = 0
    links = 0
    tweets = 0
    videos = 0
    for number, section in enumerate(edition.get("sections") or [], start=1):
        where = f"section {number}"
        if not section.get("heading"):
            problems.append(f"{where}: missing heading")
        paragraphs = section.get("paragraphs") or []
        if not paragraphs:
            problems.append(f"{where}: needs at least one paragraph")
        for paragraph in paragraphs:
            words += word_count(paragraph)
            for label, url in LINK.findall(paragraph):
                links += 1
                if not URL.match(url):
                    problems.append(f"{where}: link '{label}' has a malformed URL")
                elif blocked_domain(url):
                    problems.append(f"{where}: link '{label}' goes to {blocked_domain(url)}, which CLAUDE.md rules out")
        quote = section.get("quote")
        if quote:
            if not quote.get("text") or not quote.get("speaker"):
                problems.append(f"{where}: a quote needs text and speaker")
            elif len(quote["text"].split()) > 40:
                problems.append(f"{where}: quote is longer than 40 words")
            if not isinstance(quote.get("source"), int) or not 1 <= quote["source"] <= len(sources):
                problems.append(f"{where}: quote.source must be a source number from 1 to {len(sources)}")
        if section.get("tweet"):
            tweets += 1
            if not TWEET.match(section["tweet"]):
                problems.append(f"{where}: tweet must be a post permalink like https://x.com/handle/status/123")
            elif section["tweet"].split("/")[3].lower() in BLOCKED_X_HANDLES:
                problems.append(f"{where}: the X post comes from @{section['tweet'].split('/')[3]}, which CLAUDE.md rules out")
        if section.get("video"):
            videos += 1
            if not VIDEO.match(section["video"]):
                problems.append(f"{where}: video must look like https://www.youtube.com/watch?v=<11-character id>")
        story = section.get("story")
        if story:
            daily = editions_dir / f"{story}.json"
            if not daily.exists():
                problems.append(f"{where}: story {story} has no file in editions/")
            elif json.loads(daily.read_text()).get("publishable") is False:
                problems.append(f"{where}: story {story} was not published")
    low, high = WORD_RANGE.get(edition.get("edition"), (0, 10**6))
    if not low <= words <= high:
        problems.append(f"sections hold {words} words, expected {low} to {high}")
    if links == 0:
        problems.append("no inline source links in the sections")
    if not any((section.get("quote") or {}).get("text") for section in edition.get("sections") or []):
        problems.append("needs at least one verbatim quote from a named person")
    if videos > 1:
        problems.append("use one YouTube video per edition at most")
    if tweets > 3:
        problems.append("too many X posts, keep the strongest two or three")
    check_stats(edition, problems)


def check_stats(edition, problems):
    """stats are optional: up to three, each stated word for word in the sections and tied to a source."""
    stats = edition.get("stats")
    if stats is None:
        return
    sources = edition.get("sources") or []
    if not isinstance(stats, list) or len(stats) > 3:
        problems.append("stats must be a list of at most three")
        return
    text = " ".join(LINK.sub(r"\1", p) for s in edition.get("sections") or [] for p in s.get("paragraphs") or []).lower()
    for number, stat in enumerate(stats, start=1):
        where = f"stat {number}"
        value = str(stat.get("value") or "")
        label = str(stat.get("label") or "")
        if not value or not re.search(r"\d", value) or len(value) > 16:
            problems.append(f"{where}: value needs a number and 16 characters or fewer")
        elif value.lower() not in text:
            problems.append(f"{where}: value '{value}' must appear word for word in the sections")
        if not label or len(label.split()) > 10:
            problems.append(f"{where}: label needs 1 to 10 words")
        if not isinstance(stat.get("source"), int) or not 1 <= stat["source"] <= len(sources):
            problems.append(f"{where}: source must be a source number from 1 to {len(sources)}")


def check(path):
    problems = []
    try:
        edition = json.loads(path.read_text())
    except ValueError as error:
        return [f"not valid JSON: {error}"]
    if edition.get("id") != path.stem:
        problems.append(f"id must match the file name ({path.stem})")
    if edition.get("id") != f"{edition.get('date')}-{edition.get('edition')}":
        problems.append("id must be <date>-<edition>")
    if edition.get("publishable") is False:
        if not edition.get("reason"):
            problems.append("an unpublishable edition needs a reason")
        return problems

    for field in ("id", "edition", "date", "title", "dek", "topic", "why_it_matters"):
        if not isinstance(edition.get(field), str) or not edition[field].strip():
            problems.append(f"missing {field}")
    if edition.get("edition") not in ("daily", "weekly"):
        problems.append("edition must be daily or weekly")
    if not DATE.match(str(edition.get("date", ""))):
        problems.append("date must be YYYY-MM-DD")
    if edition.get("topic") not in TOPICS:
        problems.append(f"topic must be one of: {', '.join(TOPICS)}")
    if len(edition.get("title", "")) > 70:
        problems.append("title is longer than 70 characters")
    if len(edition.get("dek", "")) > 200:
        problems.append("dek is longer than 200 characters")
    summary = edition.get("summary") or []
    if not 2 <= len(summary) <= 4 or not all(isinstance(line, str) and line.strip() for line in summary):
        problems.append("summary needs two to four short lines")
    if edition.get("edition") == "weekly" and not edition.get("watch_next"):
        problems.append("a week in review needs watch_next")

    sources = edition.get("sources") or []
    if not sources:
        problems.append("needs sources")
    for number, source in enumerate(sources, start=1):
        for field in ("publisher", "title", "url", "date"):
            if not source.get(field):
                problems.append(f"source {number}: missing {field}")
        if source.get("url") and not URL.match(source["url"]):
            problems.append(f"source {number}: malformed URL")
        elif source.get("url") and blocked_domain(source["url"]):
            problems.append(f"source {number}: {blocked_domain(source['url'])} is an agency or consultant, which CLAUDE.md rules out")
        if source.get("date") and not DATE.match(source["date"]):
            problems.append(f"source {number}: date must be YYYY-MM-DD")

    sections = edition.get("sections") or []
    if not sections:
        problems.append("needs sections")
    check_sections(edition, path.parent, problems)

    seo = edition.get("seo") or {}
    keyword = (seo.get("focus_keyword") or "").lower()
    description = seo.get("meta_description") or ""
    if not keyword or len(keyword.split()) > 5:
        problems.append("seo.focus_keyword needs one to five words")
    if not 120 <= len(description) <= 170:
        problems.append(f"seo.meta_description is {len(description)} characters, expected 120 to 170")
    if keyword and keyword not in description.lower():
        problems.append("seo.meta_description must contain the focus keyword")
    if keyword and keyword not in (edition.get("title", "") + " " + edition.get("dek", "")).lower():
        problems.append("the focus keyword must appear in the title or dek")
    return problems


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python3 tools/check_edition.py editions/<id>.json")
    path = Path(sys.argv[1])
    problems = check(path)
    for problem in problems:
        print(f"- {problem}")
    print(f"{'FAIL' if problems else 'OK'} {path}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()

