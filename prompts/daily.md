# Story of the day

Runs Monday to Saturday. CLAUDE.md sets the voice, sourcing, embed and file rules.

1. Get today's date in Eastern time with `TZ=America/New_York date +%F`. The edition id is <date>-daily. If editions/<id>.json already exists, stop and report that today's story is done.
2. Read the titles and topics of the last seven files in editions/ so you don't repeat a story.
3. Build the candidate list as CLAUDE.md describes, starting with Techmeme and the trade outlets' newest articles. Shortlist five candidates with the outlets that covered each one and when it was first reported.
4. Pick the story with the most reach and consequence, using the ranking in CLAUDE.md. When two candidates are close, prefer the one on a different topic from yesterday's.
5. Open the original announcement and at least one independent report. Take at least one verbatim quote from a named person, 30 words or fewer. Note the numbers the sources state for `stats`. Search for the original X post and a YouTube video as CLAUDE.md describes, and add them to the sections they support.
6. Write the edition.
   - Use 450 to 700 words across the sections.
   - Write three or four sections. The first says what happened, who did it and when. The middle ones explain how it works and who it affects. The last covers what is still unknown or what comes next.
   - Link sources inline where you use them.
   - Address `why_it_matters` to a business owner or marketing lead and end it with one concrete thing to check or change.
   - Make `seo.focus_keyword` the phrase someone would search for this news. Put it in the title or dek and in the meta description.
7. Save editions/<id>.json, run the checker, then commit and push to main as CLAUDE.md describes.
8. Finish with one line giving the file name, the title, whether it is publishable, and any sources you could not open.

