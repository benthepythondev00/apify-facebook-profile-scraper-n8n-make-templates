# Facebook Profile & Page Scraper n8n & Make Workflow Templates for Apify (MIT)

This repository provides three ready-to-import n8n workflows and three matching Make.com scenario blueprints for [Facebook Profile & Page Scraper: Email, Phone, Followers](https://apify.com/benthepythondev/facebook-profile-scraper) on Apify. Each template calls `POST https://api.apify.com/v2/acts/benthepythondev~facebook-profile-scraper/run-sync-get-dataset-items?clean=true&format=json` with your `APIFY_TOKEN` Bearer header and returns 31 structured fields per public Facebook Page or professional profile (name, id, username, verified badge, category, bio, exact followers, work, education, city, published email, phone, address, external links, Intro card lines, images, and latest post date) without a Facebook login, cookies, or a browser.

> **Data use notice:** Public Facebook profiles and Pages can contain personal data (such as names, handles, or published contact details). You are responsible for ensuring a lawful basis under GDPR and applicable privacy laws, collecting only what you need, and complying with applicable terms. This repository is independent and is not affiliated with, endorsed by, or sponsored by Meta or Facebook.

- **Apify Actor:** [benthepythondev/facebook-profile-scraper](https://apify.com/benthepythondev/facebook-profile-scraper) (Actor ID `19ZzY3r1jOD4w2Wa0`, 49 total users, 21 users in the last 30 days, 2,121 total runs, 99.7% 30-day success rate)
- **Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~facebook-profile-scraper/run-sync-get-dataset-items?clean=true&format=json`
- **Companion MCP server:** [benthepythondev00/apify-facebook-profile-scraper-mcp](https://github.com/benthepythondev00/apify-facebook-profile-scraper-mcp)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify run `CFTFAhkrUNFbidmn4`, dataset `hjxjfkGQHWptpuUJq`, `zuck`, `NASA`, and `Millyscommunitycafe`)

## Included templates

| Template | n8n file | Make.com blueprint | What it automates |
|---|---|---|---|
| Facebook Page Lead Enrichment | `workflows/n8n/facebook-page-lead-enrichment.json` | `workflows/make/facebook-page-lead-enrichment.blueprint.json` | Daily batch pull of public Facebook Pages extracting published `email`, `phone`, `address`, `primaryWebsite`, `category`, `followers`, `verified`, and `hasContact` for HubSpot, Airtable, or Google Sheets |
| Facebook Competitor Audience Monitor | `workflows/n8n/facebook-competitor-audience-monitor.json` | `workflows/make/facebook-competitor-audience-monitor.blueprint.json` | Daily competitor Page tracking computing `talkingAboutRatioPct`, `followers`, `following`, `wereHere`, `postsVisible`, and `latestPostAt` for Slack, Notion, or Sheets |
| Facebook Creator Vetting Pipeline | `workflows/n8n/facebook-creator-vetting-pipeline.json` | `workflows/make/facebook-creator-vetting-pipeline.blueprint.json` | Weekly creator shortlist enrichment extracting `workSummary`, `educationSummary`, `currentCity`, `bio`, `verified`, and `audienceTier` (`mega`, `macro`, `mid`, `micro`) for influencer ops |

## How to import into n8n (3 steps)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and review the Actor on [Apify Store](https://apify.com/benthepythondev/facebook-profile-scraper).
2. In n8n, set the `APIFY_TOKEN` environment variable (or replace `={{ 'Bearer ' + $env.APIFY_TOKEN }}` in the HTTP Request node header with your Apify Bearer credential).
3. Open a new workflow in n8n, select **Import from File**, and upload any JSON file from `workflows/n8n/`.

## How to import into Make.com (3 steps)

1. Open your Make.com dashboard and create a new Scenario.
2. Click the bottom toolbar menu (**...**), choose **Import Blueprint**, and upload any `.blueprint.json` file from `workflows/make/`.
3. Open module 1 (`HTTP - Make a request`) and replace `{{YOUR_APIFY_TOKEN}}` in the `Authorization` header with your token from [Apify Console Integrations](https://console.apify.com/settings/integrations).

## Copy-paste code quickstarts

### cURL (`examples/curl_quickstart.sh`)

```bash
curl --request POST \
  --url "https://api.apify.com/v2/acts/benthepythondev~facebook-profile-scraper/run-sync-get-dataset-items?clean=true&format=json" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN" \
  --header "Content-Type: application/json" \
  --data '{"profiles":["https://www.facebook.com/zuck","https://www.facebook.com/NASA","https://www.facebook.com/Millyscommunitycafe"],"maxItems":3}'
```

### Node.js (`examples/fetch_profiles.mjs`) and Python (`examples/fetch_profiles.py`)

```bash
APIFY_TOKEN=YOUR_APIFY_TOKEN node examples/fetch_profiles.mjs zuck NASA Millyscommunitycafe
APIFY_TOKEN=YOUR_APIFY_TOKEN python3 examples/fetch_profiles.py zuck NASA Millyscommunitycafe
```

## Live sample response (verified 2026-12-25)

The full 3-profile live dataset from Apify run `CFTFAhkrUNFbidmn4` (dataset `hjxjfkGQHWptpuUJq`) is committed in `examples/live-sample-response.json`. Excerpt for `Millyscommunitycafe`:

```json
{
  "profileId": "100055273847808",
  "pageId": "1768888423385232",
  "url": "https://www.facebook.com/Millyscommunitycafe",
  "username": "Millyscommunitycafe",
  "name": "Milly's",
  "profileType": "page",
  "category": "Coffee shop",
  "verified": false,
  "followers": 1885,
  "email": "smiller@millyscommunitycafe.com",
  "phone": "(720) 830-5166",
  "address": "15600 E. Alameda Parkway, Aurora, CO, United States, Colorado",
  "externalLinks": ["http://www.millyscommunitycafe.com/"],
  "latestPostAt": "2026-12-24T00:13:02+00:00",
  "scrapedAt": "2026-12-25T09:53:36.650076+00:00"
}
```

## Apify pay-per-event pricing

Verified from [Facebook Profile & Page Scraper on Apify](https://apify.com/benthepythondev/facebook-profile-scraper) on 2026-12-25. Private, missing, or duplicate profiles are not saved to the dataset and cost $0.

| Apify Plan | Per Saved Profile (`apify-default-dataset-item`) | Per 1,000 Profiles | Actor Start (`apify-actor-start`, per GB) |
|---|---|---|---|
| Free | $0.0045 | $4.50 | $0.005 |
| Bronze | $0.0042 | $4.20 | $0.00475 |
| Silver | $0.0039 | $3.90 | $0.0045 |
| Gold and up | $0.0036 | $3.60 | $0.00425 |

## Run offline validation tests

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

The test suite validates every n8n workflow JSON, executes every n8n Code node in Node.js against `examples/live-sample-response.json`, validates every Make.com blueprint structure, and checks `schema.jsonld` and `llms.txt`.

## Frequently asked questions

### Do these workflows require a Facebook account, cookies, or a custom proxy pool?
No. All authentication uses your Apify API token (`APIFY_TOKEN`). The Actor reads public logged-out Facebook Pages and professional profiles without a browser.

### Can I connect Google Sheets, Airtable, HubSpot, Notion, or Slack?
Yes. Every n8n Code node and Make.com `SetVariables` module outputs flat numeric and text fields (`username`, `name`, `url`, `category`, `followers`, `email`, `phone`, `address`, `primaryWebsite`, `latestPostAt`, `scrapedAt`) ready to map into any downstream app.

### Is there an MCP server for Claude, Cursor, or ChatGPT?
Yes. See the companion MIT-licensed MCP wrapper kit: [benthepythondev00/apify-facebook-profile-scraper-mcp](https://github.com/benthepythondev00/apify-facebook-profile-scraper-mcp).
