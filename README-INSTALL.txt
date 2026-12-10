SUPERGENIC - Free Hacker News Jobs Automation

What it does
- Reads the public Hacker News Firebase API.
- Fetches the 15 newest job-story posts.
- Saves structured results to data/hn_jobs.json.
- Runs daily at 06:17 UTC (08:17 Egypt time during UTC+2), or manually from GitHub Actions.

No TinyFish, paid proxy, API key, or third-party paid service is required.

Files
- scripts/fetch_hn_jobs.py: fetcher using Python standard library only.
- .github/workflows/update-hn-jobs.yml: scheduled and manual GitHub Actions workflow.
- data/hn_jobs.json: generated data file.

To run manually
1. Open the repository on GitHub.
2. Select Actions.
3. Choose "Update Hacker News Jobs".
4. Select "Run workflow".

The workflow only creates/updates data/hn_jobs.json. It does not modify existing website pages, media, or other repository content.
