# ROI News Desk

This repository holds the editions of ROI Amplified News, published at https://staging41.roiamplified.com/news/ until the redesigned site goes live at roiamplified.com. Two Claude scheduled tasks write here.

- **ROI News · Story of the day** runs Monday to Saturday at 6:37 am Eastern and follows prompts/daily.md.
- **ROI News · Week in review** runs Sunday at 7:37 am Eastern and follows prompts/weekly.md.

Each run adds one JSON file to editions/ and pushes it to main. The website downloads main every hour and publishes new or changed editions. A file with `"publishable": false` stays in the record and never appears on the site.

## Readers

Owners and marketing leads at small and mid-size businesses, such as law firms, medical practices, B2B software companies, local service companies and venues. They pay for search, ads, social, a website and a CRM, and they want to know what changed and whether it touches their budget. ROI Amplified is a full-service digital marketing agency in Tampa, Florida.

## Voice

- Plain words and stated facts in short sentences. Explain any term a business owner might not know, for example "AI Overviews, the AI answers at the top of Google results".
- Name the company and the change in the headline. Use sentence case, with no clickbait, exclamation marks or emoji.
- Keep the reporting in the sections and our view in `why_it_matters`.
- Attribute every claim. Write "Google says" or "according to Search Engine Land" for anything we have not confirmed ourselves.
- Write in your own words. Quote short passages only, never more than 40 words from any one source.
- Leave ROI Amplified out of the story. The site adds its own closing band.
- Never mention ROI clients, client results, star ratings or review counts.
- Write dates out (December 15, 2026) and use US spelling.

## Sources

Choose stories from these outlets and first-party newsrooms. Cite the original announcement whenever one exists.

- Trade press: Search Engine Land, Search Engine Roundtable, Search Engine Journal, MarTech, Marketing Dive, Adweek, Ad Age, Digiday, Social Media Today, PPC Land.
- Tech and business press: TechCrunch, The Verge, Axios, Reuters, Bloomberg.
- First party: Google Search Central blog, Google Ads & Commerce blog, Google's The Keyword, Google's Search Liaison and Ads Liaison on X, Microsoft Advertising blog, Meta Newsroom and Meta for Business, LinkedIn, TikTok Newsroom, YouTube Official Blog, HubSpot, Salesforce, Shopify, OpenAI, Anthropic, Apple Newsroom.

## Choosing the story

Rank the candidates from the reporting window by these three tests.

1. Reach. How many of the outlets above covered it, and how much discussion it drew from marketers on X, LinkedIn and YouTube.
2. Consequence. Whether it changes what a small or mid-size business should spend, test or fix in search, ads, social, email, its website or its CRM.
3. Confirmation. A first-party announcement or two independent reports.

Skip a story the last seven editions already covered unless something material changed. Skip rumors, funding rounds, earnings, executive moves and awards unless they change what marketers can do.

## Verifying

- Open every source you cite with WebFetch. When a page will not load, confirm it through WebSearch results and list it in your final message.
- Record the publisher, title, URL and publication date of each source. Use the canonical article URL without tracking parameters.
- A quote must be the verbatim words of a named person, taken from a source you list, with that source's number. Never put a paraphrase in quotation marks.
- Never guess or build a URL. Every link, X post and YouTube video must come from a page or search result you saw in this run.

## X posts and YouTube videos

- Add an X post to a section only when it is the original post from a person or company central to the story, such as the company itself, its liaison, the reporter who broke it or a well-known practitioner reacting with substance. Use its permalink, https://x.com/<handle>/status/<id>. Leave it out when you cannot confirm the permalink.
- Add a YouTube video only when it comes from the company involved, a trade outlet or a recognized practitioner and explains this specific change. Use https://www.youtube.com/watch?v=<id>. Use one video per edition at most, and leave it out when nothing fits.
- A daily usually carries one or two of these. Never pad a story with loosely related posts.

## Edition format

Save each edition as editions/<id>.json. The id is YYYY-MM-DD-daily or YYYY-MM-DD-weekly, using today's date in America/New_York.

```json
{
  "id": "2026-12-16-daily",
  "edition": "daily",
  "date": "2026-12-16",
  "title": "Headline, 70 characters or fewer",
  "dek": "One or two sentences under the headline, 200 characters or fewer.",
  "topic": "AI search & SEO",
  "summary": ["Three short bullets", "that tell the whole story", "in plain words"],
  "sections": [
    {
      "heading": "What changed",
      "paragraphs": ["Text with inline source links like [Google's announcement](https://blog.google/...)."],
      "quote": { "text": "Verbatim words.", "speaker": "Name, title", "source": 1 },
      "tweet": "https://x.com/handle/status/1234567890123456789",
      "video": "https://www.youtube.com/watch?v=abcdefghijk"
    }
  ],
  "why_it_matters": "Two to four sentences for a business owner, ending with one thing to check or do.",
  "watch_next": "Weekly only. What to watch next week.",
  "sources": [
    { "publisher": "Search Engine Land", "title": "Article title", "url": "https://searchengineland.com/...", "date": "2026-12-15" }
  ],
  "seo": { "meta_description": "140 to 160 characters that include the focus keyword.", "focus_keyword": "two to four words" },
  "publishable": true,
  "reason": ""
}
```

- `quote`, `tweet` and `video` are optional in each section. `quote.source` is the 1-based position in `sources`.
- In a week in review, a section can also carry `"story": "<daily id>"` so the site links to our full story.
- Topics are "AI search & SEO", "Paid media", "Social media", "CRM & martech", "Websites & analytics", "Email & automation" and "Industry".
- When nothing in the window meets the bar, or the central claim cannot be confirmed, still write the file with `"publishable": false` and one sentence in `reason`. The site skips it.

## Before you push

Run `python3 tools/check_edition.py editions/<id>.json` and fix everything it reports. Commit only that file with the message "News: <id> · <title>" and push it with `git push origin HEAD:main`. If the push to main is rejected, report the error in your final message.

