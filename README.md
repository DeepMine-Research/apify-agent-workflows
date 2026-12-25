# Apify Agent Workflows

## Switch from Compass, Apify or Clockworks in 10 seconds

**From $0.05/1K places, all-in, $0 start, no login. 30x cheaper than the most used Google Maps scraper on Apify.** Across the nine jobs below the gap is 4x to 34x. For the first row, change one Actor ID and keep your input:

```diff
- run = client.actor("compass/crawler-google-places").call(run_input=run_input)
+ run = client.actor("deepmine/google-maps-scraper").call(run_input=run_input)
```

<!-- price-sync: ignore -->
| Job | You use today | Preternix Actor | Starter | Business | Cheaper |
| --- | --- | --- | ---: | ---: | ---: |
| Google Maps places | `compass/crawler-google-places` | [`deepmine/google-maps-scraper`](https://apify.com/deepmine/google-maps-scraper/input-schema) | $3.00 to **$0.07** | $1.50 to **$0.05** | **30x** |
| Instagram posts | `apify/instagram-scraper` | [`deepmine/instagram-scraper`](https://apify.com/deepmine/instagram-scraper/input) | $2.30 to **$0.08** | $1.50 to **$0.08** | **18x** |
| TikTok videos | `clockworks/tiktok-scraper` | [`deepmine/tiktok-scraper`](https://apify.com/deepmine/tiktok-scraper/input-schema) | $3.00 to **$0.17** | $1.70 to **$0.15** | **11x** |
| YouTube videos | `streamers/youtube-scraper` | [`deepmine/youtube-scraper`](https://apify.com/deepmine/youtube-scraper) | $3.00 to **$0.25** | $2.40 to **$0.19** | **11x** |
| LinkedIn jobs | `curious_coder/linkedin-jobs-scraper` | [`deepmine/linkedin-jobs-search`](https://apify.com/deepmine/linkedin-jobs-search/input-schema) | $1.00 to **$0.055** | $1.00 to **$0.049** | **18x** |
| Meta Ad Library ads | `apify/facebook-ads-scraper` | [`deepmine/meta-ad-library`](https://apify.com/deepmine/meta-ad-library/input-schema) | $5.00 to **$0.13** | $3.40 to **$0.10** | **34x** |
| Reddit posts | `automation-lab/reddit-scraper` | [`deepmine/reddit-scraper`](https://apify.com/deepmine/reddit-scraper) | $1.00 to **$0.07** | $0.60 to **$0.05** | **12x** |
| Amazon products | `junglee/Amazon-crawler` | [`deepmine/amazon-scraper`](https://apify.com/deepmine/amazon-scraper) | $4.00 to **$0.25** | $3.00 to **$0.19** | **15x** |
| Airbnb stays | `tri_angle/airbnb-scraper` | [`deepmine/airbnb-scraper`](https://apify.com/deepmine/airbnb-scraper) | $2.00 to **$0.29** | $1.00 to **$0.22** | **4x** |

USD per 1,000 results, Apify Store list prices checked December 24, 2026. "Cheaper" is the smallest gap over the Free, Starter, Scale and Business plans, rounded down. Start fees and add-ons of the other Actors are left out.

**Input mapping, first row:** `searchStringsArray`, `locationQuery`, `maxCrawledPlacesPerSearch`, `startUrls`, `placeIds` and `maxReviews` keep their names. Website emails, phones, social links and every filter are in the price. Not offered: named employee leads and AI competitor analysis.

What you pay on each plan, with a $0 start fee:

| Preternix price per 1,000 | Free | Starter | Scale | Business |
| --- | ---: | ---: | ---: | ---: |
| `deepmine/google-maps-scraper` (places) | $0.07 | $0.07 | $0.06 | $0.05 |
| `deepmine/instagram-scraper` (Instagram results) | $0.08 | $0.08 | $0.08 | $0.08 |
| `deepmine/tiktok-scraper` (TikTok videos) | $0.17 | $0.17 | $0.16 | $0.15 |
| `deepmine/youtube-scraper` (YouTube videos) | $0.25 | $0.25 | $0.22 | $0.19 |
| `deepmine/linkedin-jobs-search` (LinkedIn jobs) | $0.055 | $0.055 | $0.052 | $0.049 |
| `deepmine/meta-ad-library` (ads) | $0.13 | $0.13 | $0.11 | $0.10 |
| `deepmine/reddit-scraper` (Reddit results) | $0.07 | $0.07 | $0.06 | $0.05 |
| `deepmine/amazon-scraper` (Amazon products) | $0.25 | $0.25 | $0.22 | $0.19 |
| `deepmine/airbnb-scraper` (Airbnb listings) | $0.34 | $0.29 | $0.25 | $0.22 |

You need an Apify account and token to run the Actors. The other rows can use different field names, so check the [converter guides](#competitor-migrations) before you switch them.

**Ready to import:** n8n, Make and MCP files for the first eight jobs are at https://github.com/Preternix/apify-n8n-templates. Switch guides are at https://preternix.com/switch/ and all templates at https://preternix.com/templates/ on our site.

Ten workflow kits for collecting public web data with DeepMine Actors on Apify. Pick a kit to monitor a brand, find business leads, compare ads or products, track listings, or build a knowledge base with source links.

[Connect MCP](#connect-apify-mcp-in-60-seconds) · [Install the router skill](#install-the-agent-skill-in-60-seconds) · [Find a migration converter](#competitor-migrations) · [Import an n8n template](#n8n-templates)

> **Running 100k+ rows a month?** Email enterprise@preternix.com for a free 1,000-row side-by-side test and a Business plan cost projection.

### Switch from Streamers, HarvestAPI, Valig or Lergassy in 10 seconds

Change the Actor ID the same way. The last column says what happens to a saved input.

<!-- price-sync: ignore -->
| Job | You use today | Change to | Starter | Business | Cheaper | Your input |
| --- | --- | --- | ---: | ---: | ---: | --- |
| Google Maps reviews | `compass/Google-Maps-Reviews-Scraper` | `deepmine/google-maps-reviews-scraper` | $0.45 to **$0.035** | $0.30 to **$0.025** | **12x** | All 9 input fields keep their names |
| TikTok followers and following | `clockworks/tiktok-followers-scraper` | `deepmine/tiktok-followers-scraper` | $1.00 to **$0.12** | $1.00 to **$0.09** | **8x** | `profiles`, `maxFollowersPerProfile` and `maxFollowingPerProfile` are read as they are |
| TikTok videos by sound | `clockworks/tiktok-sound-scraper` | `deepmine/tiktok-sound-videos` | $4.00 to **$0.12** | $2.00 to **$0.09** | **22x** | Paste music links or sound IDs into `sounds` |
| YouTube Shorts by channel | `streamers/youtube-shorts-scraper` | `deepmine/youtube-shorts-scraper` | $3.00 to **$0.13** | $2.40 to **$0.10** | **22x** | `channels`, `maxResultsShorts` and `oldestPostDate` keep their names |
| LinkedIn profiles by link | `harvestapi/linkedin-profile-scraper` | `deepmine/linkedin-profile-scraper` | $4.00 to **$0.29** | $3.20 to **$0.29** | **11x** | `queries`, `urls` and `publicIdentifiers` are read as they are |
| LinkedIn companies | `harvestapi/linkedin-company` | `deepmine/linkedin-company-scraper` | $4.00 to **$0.25** | $2.50 to **$0.20** | **12x** | `companies` keeps its name |
| LinkedIn company posts | `harvestapi/linkedin-company-posts` | `deepmine/linkedin-company-posts` | $2.00 to **$0.35** | $1.50 to **$0.25** | **5x** | `targetUrls`, `maxPosts` and `postedLimit` are read as they are |
| LinkedIn jobs by keyword | `valig/linkedin-jobs-scraper` | `deepmine/linkedin-jobs-search` | $0.36 to **$0.055** | $0.28 to **$0.049** | **5x** | `keywords`, `location`, `datePosted`, `companyName`, `limit` and 7 more are read as they are |
| YouTube comments | `lergassy/youtube-comments-scraper` | `deepmine/youtube-comments-scraper` | $0.45 to **$0.10** | $0.35 to **$0.06** | **4x** | Use our field names: `startUrls` and `maxComments` |
| LinkedIn profiles | `lergassy/linkedin-profile-scraper` | `deepmine/linkedin-profile-scraper` | $3.00 to **$0.29** | $3.00 to **$0.29** | **10x** | `profileUrls` keeps its name |
| TikTok followers and following | `harshmaur/tiktok-scraper` | `deepmine/tiktok-followers-scraper` | $0.194 to **$0.12** | $0.18 to **$0.09** | **1.6x** | `profiles`, `maxFollowersPerProfile` and `maxFollowingPerProfile` are read as they are |
| Reddit posts, comments and search | `harshmaur/reddit-scraper` | `deepmine/reddit-scraper` | $1.80 to **$0.07** | $1.50 to **$0.05** | **25x** | `searchTerms`, `subredditUrls`, `maxPostsCount` and `crawlCommentsPerPost` are read as they are |
| LinkedIn company profiles, lowest price | `scrapeverse/linkedin-company-profile-scraper` | `deepmine/linkedin-company-scraper` | $1.20 to **$0.25** | $1.20 to **$0.20** | **4x** | Put your links in `companies` |

USD per 1,000 results, Apify Store list prices checked December 24, 2026. "Cheaper" is the smallest gap over the Free, Starter, Scale and Business plans, rounded down. Start fees and add-ons of the other Actors are left out. From January 7, 2027, the Apify Store record of `harshmaur/tiktok-scraper` shows $0.25 on Free, $0.24 on Starter, $0.24 on Scale and $0.23 on Business per 1,000 accounts. Compare a small run with the columns your code reads before you move a schedule.

## Copy-paste quickstart

<!-- price-sync: actor=deepmine/google-maps-scraper -->
**Price, checked December 24, 2026:** [Google Maps Scraper](https://apify.com/deepmine/google-maps-scraper/input-schema) costs $0.07 on Free and $0.05 on Business per 1,000 places, with no start fee.

Each snippet runs it by its permanent Actor ID, `tCSAxbHnQ5BBxJOFK`, which stays the same even if the Actor is renamed. `maxTotalChargeUsd` stops the run at $0.05, well above what this small test costs.

Copy your `APIFY_TOKEN` from **Settings > API & Integrations** in Apify Console first.

**Python** (`pip install "apify-client>=2.5"`)

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("tCSAxbHnQ5BBxJOFK").call(  # Google Maps Scraper
    run_input={
        "searchStringsArray": ["coffee shops"],
        "locationQuery": "Austin, TX",
        "maxCrawledPlacesPerSearch": 10,
    },
    max_total_charge_usd=Decimal("0.05"),
)
if not isinstance(run, dict):  # apify-client 3 returns an object
    run = {"defaultDatasetId": run.default_dataset_id}
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(item)
```

**Node.js or TypeScript** (`npm install apify-client`, save as `quickstart.mjs` or `quickstart.mts`)

```typescript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('tCSAxbHnQ5BBxJOFK').call( // Google Maps Scraper
  {
    searchStringsArray: ['coffee shops'],
    locationQuery: 'Austin, TX',
    maxCrawledPlacesPerSearch: 10,
  },
  { maxTotalChargeUsd: 0.05 },
);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

**cURL** (waits for the run, then prints the dataset as JSON)

```bash
curl -sS -X POST "https://api.apify.com/v2/acts/tCSAxbHnQ5BBxJOFK/run-sync-get-dataset-items?maxTotalChargeUsd=0.05" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"searchStringsArray":["coffee shops"],"locationQuery":"Austin, TX","maxCrawledPlacesPerSearch":10}'
```

**n8n** (copy the block, click the canvas, press Ctrl+V)

```json
{
  "nodes": [
    {
      "parameters": {
        "method": "POST",
        "url": "https://api.apify.com/v2/acts/tCSAxbHnQ5BBxJOFK/run-sync-get-dataset-items?maxTotalChargeUsd=0.05",
        "authentication": "genericCredentialType",
        "genericAuthType": "httpBearerAuth",
        "sendBody": true,
        "specifyBody": "json",
        "jsonBody": "{\"searchStringsArray\":[\"coffee shops\"],\"locationQuery\":\"Austin, TX\",\"maxCrawledPlacesPerSearch\":10}",
        "options": {
          "timeout": 310000
        }
      },
      "id": "57b65b78-d890-5f49-ab08-9c5c608d3f02",
      "name": "Google Maps Scraper",
      "type": "n8n-nodes-base.httpRequest",
      "typeVersion": 4.2,
      "position": [
        0,
        0
      ]
    }
  ],
  "connections": {}
}
```

Open the node and create a **Bearer Auth** credential with your Apify token. Every result row becomes one n8n item.

**Make** (add the **HTTP** app, module **Make a request**)

| Setting | Value |
| --- | --- |
| URL | `https://api.apify.com/v2/acts/tCSAxbHnQ5BBxJOFK/run-sync-get-dataset-items?maxTotalChargeUsd=0.05` |
| Method | `POST` |
| Header | Name `Authorization`, value `Bearer YOUR_APIFY_TOKEN` |
| Body type | `Raw`, content type `JSON (application/json)` |
| Request content | `{"searchStringsArray":["coffee shops"],"locationQuery":"Austin, TX","maxCrawledPlacesPerSearch":10}` |
| Parse response | `Yes` |
| Timeout | `300` |

Add an **Iterator** on `Data` to get one bundle per row. The n8n node and the Make module wait up to 5 minutes. For longer runs, start the run with `/runs` and read its dataset when it has finished.

**Claude, Cursor and other MCP clients** (sign in to Apify when asked)

```json
{
  "mcpServers": {
    "apify-google-maps-scraper": {
      "type": "http",
      "url": "https://mcp.apify.com/?tools=call-actor,deepmine/google-maps-scraper"
    }
  }
}
```

`call-actor` is the tool that accepts a spend cap, so ask your assistant to cap the run at $0.05.

Ready inputs in [examples/presets](examples/presets), each checked against the Actor's input schema on December 24, 2026:

- [`quickstart.json`](examples/presets/quickstart.json): the input above, 10 coffee shops in Austin.
- [`dentist-leads-with-email.json`](examples/presets/dentist-leads-with-email.json): up to 50 Chicago dentists that publish an email address.
- [`restaurant-reviews.json`](examples/presets/restaurant-reviews.json): 10 Boston restaurants with their 15 newest reviews each.

The same ID is on the Actor's **API** tab in Apify Console. The name `deepmine/google-maps-scraper` works too (`deepmine~google-maps-scraper` in REST URLs).

## Choose a vertical

| Vertical | Live Repo Link | Flagship Actors | Competitor Migrations Included | n8n Templates Included |
| --- | --- | --- | --- | --- |
| Reddit | [Open kit](https://github.com/DeepMine-Research/reddit-workflows) | [Reddit Scraper](https://apify.com/deepmine/reddit-scraper), [Reddit Mentions Scraper](https://apify.com/deepmine/reddit-mentions-scraper) | [Trudax](https://github.com/DeepMine-Research/reddit-workflows/blob/main/migrations/from-trudax.md), [Automation Lab](https://github.com/DeepMine-Research/reddit-workflows/blob/main/migrations/from-automation-lab.md), [Harshmaur](https://github.com/DeepMine-Research/reddit-workflows/blob/main/migrations/from-harshmaur.md), [Fatihtahta](https://github.com/DeepMine-Research/reddit-workflows/blob/main/migrations/from-fatihtahta.md), [Clearpath](https://github.com/DeepMine-Research/reddit-workflows/blob/main/migrations/from-clearpath.md) | [9 templates](#reddit-templates) |
| YouTube | [Open kit](https://github.com/DeepMine-Research/youtube-workflows) | [YouTube Scraper](https://apify.com/deepmine/youtube-scraper), [YouTube Transcript API](https://apify.com/deepmine/youtube-transcript-scraper) | None | [3 templates](#youtube-templates) |
| TikTok | [Open kit](https://github.com/DeepMine-Research/tiktok-workflows) | [TikTok Search API](https://apify.com/deepmine/tiktok-search-api/input-schema), [TikTok Scraper](https://apify.com/deepmine/tiktok-scraper/input-schema) | [Clockworks](https://github.com/DeepMine-Research/tiktok-workflows/blob/main/migrations/from-clockworks.md), [Apidojo](https://github.com/DeepMine-Research/tiktok-workflows/blob/main/migrations/from-apidojo.md) | [2 templates](#tiktok-templates) |
| Meta Ads | [Open kit](https://github.com/DeepMine-Research/meta-ads-workflows) | [Meta Ad Library](https://apify.com/deepmine/meta-ad-library/input-schema), [Meta Ad Spy](https://apify.com/deepmine/meta-ad-spy/input-schema) | [Apify Official](https://github.com/DeepMine-Research/meta-ads-workflows/blob/main/migrations/from-apify-facebook-ads.md), [Curious Coder](https://github.com/DeepMine-Research/meta-ads-workflows/blob/main/migrations/from-curious-coder-ads.md) | [2 templates](#meta-ads-templates) |
| LinkedIn | [Open kit](https://github.com/DeepMine-Research/linkedin-workflows) | [LinkedIn Jobs Search](https://apify.com/deepmine/linkedin-jobs-search/input-schema), [LinkedIn People Search](https://apify.com/deepmine/linkedin-people-search/input-schema) | [HarvestAPI](https://github.com/DeepMine-Research/linkedin-workflows/blob/main/migrations/from-harvestapi.md), [Curious Coder](https://github.com/DeepMine-Research/linkedin-workflows/blob/main/migrations/from-curious-coder-jobs.md) | [2 templates](#linkedin-templates) |
| Google Maps | [Open kit](https://github.com/DeepMine-Research/google-maps-workflows) | [Google Maps Scraper](https://apify.com/deepmine/google-maps-scraper/input-schema), [Google Reviews Scraper](https://apify.com/deepmine/google-reviews-scraper/input-schema) | [Compass](https://github.com/DeepMine-Research/google-maps-workflows/blob/main/migrations/from-compass-places.md) | [6 templates](#google-maps-templates) |
| Instagram | [Open kit](https://github.com/DeepMine-Research/instagram-workflows) | [Instagram Profile Scraper](https://apify.com/deepmine/instagram-profile-scraper/input), [Instagram Reels Scraper](https://apify.com/deepmine/instagram-reels-scraper/input) | [Apify Official](https://github.com/DeepMine-Research/instagram-workflows/blob/main/migrations/from-apify-instagram.md), [Dami Studio](https://github.com/DeepMine-Research/instagram-workflows/blob/main/migrations/from-dami-instagram.md) | [2 templates](#instagram-templates) |
| SERP & RAG | [Open kit](https://github.com/DeepMine-Research/serp-rag-workflows) | [Google Search Scraper](https://apify.com/deepmine/google-search-scraper), [RAG Web Browser](https://apify.com/deepmine/rag-web-browser) | [Apify Official](https://github.com/DeepMine-Research/serp-rag-workflows/blob/main/migrations/from-apify-google-search.md) | [2 templates](#serp-rag-templates) |
| Amazon & E-commerce | [Open kit](https://github.com/DeepMine-Research/amazon-ecommerce-workflows) | [Amazon Scraper](https://apify.com/deepmine/amazon-scraper) | [Junglee](https://github.com/DeepMine-Research/amazon-ecommerce-workflows/blob/main/migrations/from-junglee.md), [Axesso](https://github.com/DeepMine-Research/amazon-ecommerce-workflows/blob/main/migrations/from-axesso.md) | [2 templates](#amazon-ecommerce-templates) |
| Real Estate & Travel | [Open kit](https://github.com/DeepMine-Research/real-estate-travel-workflows) | [Zillow Scraper](https://apify.com/deepmine/zillow-scraper), [Airbnb Scraper](https://apify.com/deepmine/airbnb-scraper) | [Maxcopell](https://github.com/DeepMine-Research/real-estate-travel-workflows/blob/main/migrations/zillow-scraper.md), [Tri_angle](https://github.com/DeepMine-Research/real-estate-travel-workflows/blob/main/migrations/airbnb-booking-travel.md), [Voyager](https://github.com/DeepMine-Research/real-estate-travel-workflows/blob/main/migrations/airbnb-booking-travel.md) | [2 templates](#real-estate-travel-templates) |

## Connect Apify MCP in 60 seconds

Pick a preset based on the tools you need:

| Preset | Verticals |
| --- | --- |
| [Marketing & Growth](mcp/cursor-mcp-marketing-growth.json) | Meta Ads, TikTok, Instagram, Reddit, YouTube |
| [Sales & Leads](mcp/cursor-mcp-sales-leads.json) | Google Maps, LinkedIn, SERP & RAG |
| [E-commerce & Property](mcp/cursor-mcp-ecommerce-property.json) | Amazon & E-commerce, Real Estate & Travel |

| Client | Where to put the config |
| --- | --- |
| Claude Desktop | Install Node.js 22+. Open **Settings → Developer → Edit Config**, then merge the [all-vertical preset](mcp/claude-desktop-all-verticals.json) into `mcpServers`. Replace `YOUR_APIFY_TOKEN` in your private config and restart Claude Desktop. |
| Cursor | Merge your chosen preset into `.cursor/mcp.json` under `mcpServers`. Open the MCP settings and connect through Apify OAuth. |
| VS Code | Merge the [VS Code preset](mcp/vscode-mcp.json) into `.vscode/mcp.json` under `servers`. Run **MCP: List Servers**, start the group you need, and sign in when prompted. |
| Claude Code | Merge the [Claude Code preset](mcp/claude-code-mcp.json) into `.mcp.json` at your project root under `mcpServers`. Approve the project server and use `/mcp` to authenticate through Apify OAuth. |
| Windsurf | In Cascade's MCP settings, add the `url` from your chosen preset as a remote HTTP server and sign in if prompted. |

Keep your token out of project files and Git. For remote clients, start with one group to keep the tool list focused. After connecting, try: **“Inspect the input for `deepmine/google-maps-scraper` and draft a five-result search for bakeries in Chicago. Show me the input before running it.”** Use the Sales & Leads preset for this example.

## Install the Agent Skill in 60 seconds

Copy the whole [`skills/apify-agent-workflows/`](skills/apify-agent-workflows/) folder into your project's skill directory. Create the destination if needed:

| Client | Project skill directory |
| --- | --- |
| Claude Code | `.claude/skills/` |
| Cursor | `.cursor/skills/` |
| Clients with a shared Agent Skills directory | `.agents/skills/` |

Open a fresh session and ask the agent to use `apify-agent-workflows` to choose a kit and Actor. In Claude Code, you can also invoke `/apify-agent-workflows`. For clients without automatic skill loading, attach [SKILL.md](skills/apify-agent-workflows/SKILL.md) as project instructions. The skill works on its own for recommendations. Connect MCP to inspect Actor inputs or request runs.

## Competitor migrations

Switching from Trudax, Clockworks, Compass, HarvestAPI, Junglee, Axesso, Maxcopell, Tri_angle, or Apify Official? Jump straight to the converter guide for your saved input. Each guide shows the Python or Node.js command to run from its kit. Converters run offline. Review their output and compare a small sample before switching a scheduled workflow.

| Moving from | Vertical | Drop-in converter |
| --- | --- | --- |
| Trudax | Reddit | [Converter guide](https://github.com/DeepMine-Research/reddit-workflows/blob/main/migrations/from-trudax.md) |
| Clockworks | TikTok | [Converter guide](https://github.com/DeepMine-Research/tiktok-workflows/blob/main/migrations/from-clockworks.md) |
| Compass | Google Maps | [Places](https://github.com/DeepMine-Research/google-maps-workflows/blob/main/migrations/from-compass-places.md), [Reviews](https://github.com/DeepMine-Research/google-maps-workflows/blob/main/migrations/from-compass-reviews.md) |
| HarvestAPI | LinkedIn | [Converter guide](https://github.com/DeepMine-Research/linkedin-workflows/blob/main/migrations/from-harvestapi.md) |
| Junglee | Amazon & E-commerce | [Converter guide](https://github.com/DeepMine-Research/amazon-ecommerce-workflows/blob/main/migrations/from-junglee.md) |
| Axesso | Amazon & E-commerce | [Converter guide](https://github.com/DeepMine-Research/amazon-ecommerce-workflows/blob/main/migrations/from-axesso.md) |
| Maxcopell | Real Estate & Travel | [Zillow](https://github.com/DeepMine-Research/real-estate-travel-workflows/blob/main/migrations/zillow-scraper.md), [Tripadvisor](https://github.com/DeepMine-Research/real-estate-travel-workflows/blob/main/migrations/airbnb-booking-travel.md#tripadvisor) |
| Tri_angle | Real Estate & Travel | [Converter guide](https://github.com/DeepMine-Research/real-estate-travel-workflows/blob/main/migrations/airbnb-booking-travel.md#airbnb) |
| Apify Official | Meta Ads | [Converter guide](https://github.com/DeepMine-Research/meta-ads-workflows/blob/main/migrations/from-apify-facebook-ads.md) |
| Apify Official | Instagram | [Converter guide](https://github.com/DeepMine-Research/instagram-workflows/blob/main/migrations/from-apify-instagram.md) |
| Apify Official | SERP & RAG | [Google Search](https://github.com/DeepMine-Research/serp-rag-workflows/blob/main/migrations/from-apify-google-search.md), [RAG Web Browser](https://github.com/DeepMine-Research/serp-rag-workflows/blob/main/migrations/from-apify-rag-web-browser.md), [Website Content Crawler](https://github.com/DeepMine-Research/serp-rag-workflows/blob/main/migrations/from-apify-website-content-crawler.md) |
| Apidojo | TikTok | [Converter guide](https://github.com/DeepMine-Research/tiktok-workflows/blob/main/migrations/from-apidojo.md) |
| Automation Lab | Reddit | [Converter guide](https://github.com/DeepMine-Research/reddit-workflows/blob/main/migrations/from-automation-lab.md) |
| Clearpath | Reddit | [Converter guide](https://github.com/DeepMine-Research/reddit-workflows/blob/main/migrations/from-clearpath.md) |
| Curious Coder | Meta Ads | [Converter guide](https://github.com/DeepMine-Research/meta-ads-workflows/blob/main/migrations/from-curious-coder-ads.md) |
| Curious Coder | LinkedIn | [Converter guide](https://github.com/DeepMine-Research/linkedin-workflows/blob/main/migrations/from-curious-coder-jobs.md) |
| Dami Studio | Instagram | [Converter guide](https://github.com/DeepMine-Research/instagram-workflows/blob/main/migrations/from-dami-instagram.md) |
| Fatihtahta | Reddit | [Converter guide](https://github.com/DeepMine-Research/reddit-workflows/blob/main/migrations/from-fatihtahta.md) |
| Harshmaur | Reddit | [Converter guide](https://github.com/DeepMine-Research/reddit-workflows/blob/main/migrations/from-harshmaur.md) |
| Voyager | Real Estate & Travel | [Converter guide](https://github.com/DeepMine-Research/real-estate-travel-workflows/blob/main/migrations/airbnb-booking-travel.md#bookingcom) |

The [catalog](catalog/verticals.json) lists each supported source, destination Actor, selector, and converter file. The Axesso review converter targets Amazon Scraper, which returns the reviews shown on each product page when Amazon displays them.

## n8n templates

Open a JSON link, download the raw file, and choose **Import from File** in n8n. Follow the kit's setup guide to connect credentials and set inputs, limits, and destinations before activating the workflow.

### Reddit templates

[Setup and credentials](https://github.com/DeepMine-Research/reddit-workflows/blob/main/README.md) · [Reddit Brand Alerts to Slack](https://github.com/DeepMine-Research/reddit-workflows/blob/main/n8n/reddit-brand-alerts-slack.json) · [Reddit Brand Monitor to Google Sheets and CRM](https://github.com/DeepMine-Research/reddit-workflows/blob/main/n8n/reddit-brand-monitor-google-sheets-crm.json) · [Reddit Brand Sentiment Pipeline](https://github.com/DeepMine-Research/reddit-workflows/blob/main/n8n/reddit-brand-sentiment-pipeline.json) · [Reddit Comment Thread Export to Google Sheets](https://github.com/DeepMine-Research/reddit-workflows/blob/main/n8n/reddit-comment-thread-export.json) · [Reddit Lead Alerts to Slack and Notion](https://github.com/DeepMine-Research/reddit-workflows/blob/main/n8n/reddit-lead-alerts-slack-notion.json) · [Reddit Lead Finder to Google Sheets](https://github.com/DeepMine-Research/reddit-workflows/blob/main/n8n/reddit-lead-finder-sheets.json) · [Reddit Lead Monitoring to Google Sheets (No Cookies)](https://github.com/DeepMine-Research/reddit-workflows/blob/main/n8n/reddit-lead-monitoring-no-cookies.json) · [Reddit RSS Feed Replacement (Subreddit New Posts)](https://github.com/DeepMine-Research/reddit-workflows/blob/main/n8n/reddit-rss-feed-replacement.json) · [Daily Subreddit Trends Digest](https://github.com/DeepMine-Research/reddit-workflows/blob/main/n8n/subreddit-trends-digest.json)

### YouTube templates

[Setup and credentials](https://github.com/DeepMine-Research/youtube-workflows/blob/main/n8n/README.md) · [YouTube Channel Monitor to RAG and Slack](https://github.com/DeepMine-Research/youtube-workflows/blob/main/n8n/youtube-channel-monitor.json) · [YouTube Comment Sentiment Pipeline](https://github.com/DeepMine-Research/youtube-workflows/blob/main/n8n/youtube-comment-sentiment.json) · [YouTube Transcript Summarizer with Cited Timestamps](https://github.com/DeepMine-Research/youtube-workflows/blob/main/n8n/youtube-transcript-summarizer.json)

### TikTok templates

[Setup and credentials](https://github.com/DeepMine-Research/tiktok-workflows/blob/main/README.md) · [TikTok Creator Tracker to Notion](https://github.com/DeepMine-Research/tiktok-workflows/blob/main/n8n/tiktok-creator-tracker-notion.json) · [TikTok Trend Alerts to Slack and Google Sheets](https://github.com/DeepMine-Research/tiktok-workflows/blob/main/n8n/tiktok-trend-alerts-slack-sheets.json)

### Meta Ads templates

[Setup and credentials](https://github.com/DeepMine-Research/meta-ads-workflows/blob/main/n8n/README.md) · [Meta Ads Advertisers to Google Sheets and CRM](https://github.com/DeepMine-Research/meta-ads-workflows/blob/main/n8n/meta-ads-advertiser-leads-sheets.json) · [Meta Ads Creative Watch to Slack and Notion](https://github.com/DeepMine-Research/meta-ads-workflows/blob/main/n8n/meta-ads-competitor-spy-slack-notion.json)

### LinkedIn templates

[Setup and credentials](https://github.com/DeepMine-Research/linkedin-workflows/blob/main/README.md) · [LinkedIn hiring leads to Sheets and CRM](https://github.com/DeepMine-Research/linkedin-workflows/blob/main/n8n/linkedin-hiring-leads-sheets-crm.json) · [LinkedIn thought leader monitor to Slack and Notion](https://github.com/DeepMine-Research/linkedin-workflows/blob/main/n8n/linkedin-thought-leader-monitor-slack.json)

### Google Maps templates

[Setup and credentials](https://github.com/DeepMine-Research/google-maps-workflows/blob/main/README.md) · [Google Maps B2B Lead Pipeline to Sheets and HubSpot](https://github.com/DeepMine-Research/google-maps-workflows/blob/main/n8n/google-maps-b2b-lead-pipeline.json) · [Google Maps Competitor and Popular Times Tracker](https://github.com/DeepMine-Research/google-maps-workflows/blob/main/n8n/google-maps-competitor-popular-times.json) · [Google Maps Local Leads to Sheets and CRM](https://github.com/DeepMine-Research/google-maps-workflows/blob/main/n8n/google-maps-local-leads-sheets-crm.json) · [Google Maps No-Website Lead Finder](https://github.com/DeepMine-Research/google-maps-workflows/blob/main/n8n/google-maps-no-website-leads.json) · [Google Maps Review and Owner Reply Monitor](https://github.com/DeepMine-Research/google-maps-workflows/blob/main/n8n/google-maps-review-reply-monitor.json) · [Google Reviews Reputation Alerts to Slack](https://github.com/DeepMine-Research/google-maps-workflows/blob/main/n8n/google-reviews-reputation-alerts-slack.json)

### Instagram templates

[Setup and credentials](https://github.com/DeepMine-Research/instagram-workflows/blob/main/n8n/README.md) · [Instagram Brand Comments to Slack and Notion](https://github.com/DeepMine-Research/instagram-workflows/blob/main/n8n/instagram-brand-comments-monitor-slack.json) · [Instagram Creator Outreach to Sheets and CRM](https://github.com/DeepMine-Research/instagram-workflows/blob/main/n8n/instagram-creator-outreach-sheets-crm.json)

### SERP-RAG templates

[Setup and credentials](https://github.com/DeepMine-Research/serp-rag-workflows/blob/main/n8n/README.md) · [Google SERP Rank Monitor to Sheets and Slack](https://github.com/DeepMine-Research/serp-rag-workflows/blob/main/n8n/serp-rank-monitor-sheets-slack.json) · [Web Markdown Knowledge Base to Qdrant](https://github.com/DeepMine-Research/serp-rag-workflows/blob/main/n8n/web-rag-markdown-knowledge-base.json)

### Amazon Ecommerce templates

[Setup and credentials](https://github.com/DeepMine-Research/amazon-ecommerce-workflows/blob/main/README.md) · [Amazon Price and Stock Alerts to Slack and Sheets](https://github.com/DeepMine-Research/amazon-ecommerce-workflows/blob/main/workflows/n8n/amazon-price-stock-alert-slack-sheets.json) · [Amazon Review Intelligence to Notion or CRM](https://github.com/DeepMine-Research/amazon-ecommerce-workflows/blob/main/workflows/n8n/amazon-review-intelligence-notion.json)

### Real Estate Travel templates

[Setup and credentials](https://github.com/DeepMine-Research/real-estate-travel-workflows/blob/main/workflows/n8n/README.md) · [Airbnb and Booking.com Comp Prices to Notion](https://github.com/DeepMine-Research/real-estate-travel-workflows/blob/main/workflows/n8n/str-comp-pricing-tracker-notion.json) · [Zillow New Listings and Price Cuts to Slack and Sheets](https://github.com/DeepMine-Research/real-estate-travel-workflows/blob/main/workflows/n8n/zillow-deal-price-drop-alert-slack-sheets.json)

## Browse the catalog offline

Use the [machine-readable catalog](catalog/verticals.json) directly or query it with either script. Omit the vertical ID to list all ten. The scripts read local JSON and need no Apify token.

```sh
python3 scripts/catalog.py google-maps
node scripts/catalog.mjs google-maps
```

Run the offline checks with `python3 -m unittest discover -s tests -v`. If the sibling repos are elsewhere, set `WORKFLOW_SIBLINGS_ROOTS` to their parent directories, separated by your platform's path separator. Set `WORKFLOW_REQUIRE_SIBLINGS=1` to require all ten checkouts.

[MIT License](LICENSE)
