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
- Never cite, link to or embed marketing agencies, SEO or ad consultants, or other companies that sell marketing services, for example Neil Patel and NP Digital, WebFX or Single Grain. They compete with ROI Amplified and their posts sell their own services. When one of them is the only source for a claim, leave the claim out. tools/check_edition.py rejects the domains and X accounts in its blocked lists, so add new ones there.

## Choosing the story

Find candidates in this order and keep a short table of each one, the outlets that covered it and when it was first reported.

- Techmeme's front page (https://www.techmeme.com), which ranks tech stories by how widely they are covered. Look for advertising, search, social, AI and marketing software items.
- The newest articles at Search Engine Land, Search Engine Roundtable, MarTech, Marketing Dive, Adweek, Digiday, Social Media Today and PPC Land. When a page will not load, use WebSearch with the outlet's name and today's date.
- The first-party newsrooms above.

A story is in the window when its first report came in the last 36 hours, or since Saturday morning for Monday's edition. An older announcement that only now drew wide coverage can count. Say when it was first announced.

Rank the candidates by these three tests. The story covered by the most outlets on the list wins, unless a less-covered story clearly matters more to small and mid-size businesses.

1. Reach. How many of the outlets above covered it, and how much discussion it drew from marketers on X, LinkedIn and YouTube.
2. Consequence. Whether it changes what a small or mid-size business should spend, test or fix in search, ads, social, email, its website or its CRM.
3. Confirmation. A first-party announcement or two independent reports.

Skip a story the last seven editions already covered unless something material changed. Skip rumors, funding rounds, earnings, executive moves and awards unless they change what marketers can do.

## Verifying

- Open every source you cite with WebFetch. When a page will not load, confirm it through WebSearch results and list it in your final message.
- Record the publisher, title, URL and publication date of each source. Use the canonical article URL without tracking parameters.
- A quote must be the verbatim words of a named person, taken from a source you list, with that source's number. Never put a paraphrase in quotation marks.
- Never guess or build a URL. Every link, X post and YouTube video must come from a page or search result you saw in this run.

## Quotes, X posts, stats and YouTube videos

Readers see these on the page as pull quotes, embedded posts and an embedded video. The ROI News short made from each edition shows them too: the quote is read aloud on a quote card, each X post appears as a post card, each source article appears as a screenshot of its headline, and each stat appears as a large number with its label and source. Look for all of them on every story.

- Every publishable edition carries at least one verbatim quote from a named person. Good sources are the named author of the company's announcement, a spokesperson, a product lead, or an expert quoted in the coverage.
- Keep at least one quote to 30 words or fewer and put it in the first section that has one, because the short reads that quote aloud. A longer quote still appears on the site.
- Search for X posts with WebSearch, using queries such as site:x.com plus the company and the feature. Check these accounts first when they fit the topic: @searchliaison (Google Search Liaison), @adsliaison (Google Ads Liaison), @googlesearchc (Google Search Central) and @rustybrick (Barry Schwartz, Search Engine Roundtable), plus the company's own account and the accounts of the outlets above and their reporters.
- Add an X post only when it comes from the company involved, its liaison, or an outlet on the list above or one of its reporters. Leave out posts from agencies, consultants and other marketers who sell services, even well-known ones. Use the exact permalink from a search result or source page, https://x.com/<handle>/status/<id>. Never build a status URL yourself.
- Add `stats` when the sources state numbers that matter to the story, up to three per edition. Write each value exactly as your sections state it, for example "$1 billion", "30 results", "nearly 50" or "16 days", and give it a plain label of 10 words or fewer that says what was counted. The value must appear in the section text, and its source must be the article that states it. Leave out dates, ages, version numbers and any figure you worked out yourself. When a story has no meaningful number, leave `stats` out.
- Search for a video with site:youtube.com plus the company and the feature. Add one only when it comes from the company involved or an outlet on the list above, explains this specific change and was published in the last 30 days. Skip videos from agencies, consultants and course sellers. Use https://www.youtube.com/watch?v=<id>, one video per edition at most.
- Most widely covered stories have an X post worth embedding. Leave a post or video out only when nothing relevant exists, and never pad a story with loosely related ones.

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
  "stats": [
    { "value": "$1 billion", "label": "Google's FTC settlement over children's privacy", "source": 2 }
  ],
  "sources": [
    { "publisher": "Search Engine Land", "title": "Article title", "url": "https://searchengineland.com/...", "date": "2026-12-15" }
  ],
  "seo": { "meta_description": "140 to 160 characters that include the focus keyword.", "focus_keyword": "two to four words" },
  "publishable": true,
  "reason": ""
}
```

- `quote`, `tweet` and `video` are optional in each section. `quote.source` is the 1-based position in `sources`.
- `stats` is optional. `stats[].source` is the 1-based position in `sources`.
- In a week in review, a section can also carry `"story": "<daily id>"` so the site links to our full story.
- Topics are "AI search & SEO", "Paid media", "Social media", "CRM & martech", "Websites & analytics", "Email & automation" and "Industry".
- When nothing in the window meets the bar, or the central claim cannot be confirmed, still write the file with `"publishable": false` and one sentence in `reason`. The site skips it.

## Before you push

Run `python3 tools/check_edition.py editions/<id>.json` and fix everything it reports. Commit only that file with the message "News: <id> · <title>" and push it with `git push origin HEAD:main`. If the push to main is rejected, report the error in your final message.

