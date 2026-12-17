# ROI Amplified News

Daily marketing news for [ROI Amplified](https://roiamplified.com), written by the ROI News Desk, two Claude scheduled tasks in the ROI Amplified claude.ai account (alfonso@roiamplified.com, Roiamplified organization), environment “ROI News”.

| Task | When | Instructions |
| --- | --- | --- |
| ROI News · Story of the day | Monday to Saturday, 6:37 am Eastern | [prompts/daily.md](prompts/daily.md) |
| ROI News · Week in review | Sunday, 7:37 am Eastern | [prompts/weekly.md](prompts/weekly.md) |

Each run researches the news from the outlets listed in [CLAUDE.md](CLAUDE.md), writes one edition to `editions/`, checks it with `tools/check_edition.py` and pushes it to `main`.

The staging site, staging41.roiamplified.com, downloads this repository every hour and publishes new or changed editions at `/news/`. The importer lives in the theme module `roi-brand/news.php`. That hourly check only runs when someone visits staging, because SiteGround's robot check keeps outside requests away, so Armistice also runs `wp roi-news pull` over SSH at 7:15, 8:15, 9:15 and 12:15, and 6:15 pm Eastern.

## Editing and control

- Change the editorial rules or the daily and weekly steps by editing CLAUDE.md or the files in prompts/. The tasks read them on every run.
- Pause, resume or run a task now at [claude.ai/code/routines](https://claude.ai/code/routines), signed in to the ROI account: Story of the day (trig_01H9uQcw9DbZETmSdvLZTVe3) and Week in review (trig_012RZQQDqSrES8pDihNoi3JM). The earlier copies in Alfonso’s personal Claude account are paused.
- Edit a published story in WordPress. The site keeps your edit until the edition file here changes again.
- Remove a story by moving it to the trash in WordPress. The importer leaves trashed stories alone.
- Import by hand on the server with `wp roi-news pull`.

