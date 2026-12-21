# Week in review

Runs Sunday. CLAUDE.md sets the voice, sourcing, embed and file rules.

1. Get today's date in Eastern time with `TZ=America/New_York date +%F`. The edition id is <date>-weekly. If editions/<id>.json already exists, stop and report that this week's review is done.
2. Read this week's Story of the day files, Monday to Saturday. Check their sources again for corrections and follow-ups.
3. Search the outlets in CLAUDE.md for the week's other major marketing and martech news.
4. Choose the five most consequential stories of the week. Keep each daily story that still matters and fill the rest with the biggest stories the dailies missed. Group follow-ups to the same event into one section.
5. Write the edition.
   - Start the title with "Week in review: " and follow it with the thread that connects the week, 70 characters or fewer in total.
   - Write a dek of one or two sentences on that thread.
   - Give each story its own section. The heading names the company and the change. Write one news paragraph, then one paragraph on what it means for a small or mid-size business. When the story ran as a daily, set `story` to that daily's id.
   - Use 700 to 1,200 words in total, with at most two X posts and one video across the edition.
   - Give the week's most telling numbers as `stats`, at most three across the edition, and keep at least one quote to 30 words or fewer, as CLAUDE.md describes.
   - Set `topic` to the topic most of the week's stories share, or "Industry" when they are spread out.
   - Make `why_it_matters` the one decision a business owner should make this week.
   - Make `watch_next` what is scheduled or expected next week, with dates when they are known.
6. Save, check, commit and push as CLAUDE.md describes.
7. Finish with one line giving the file name, the title, whether it is publishable, and any sources you could not open.

