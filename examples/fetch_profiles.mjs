#!/usr/bin/env node
/**
 * Quickstart: fetch public Facebook profiles and Pages via Apify.
 * Usage: APIFY_TOKEN=your_token node examples/fetch_profiles.mjs zuck NASA Millyscommunitycafe
 */

const token = (process.env.APIFY_TOKEN || "").trim();
if (!token) {
  console.error("Set APIFY_TOKEN from https://console.apify.com/settings/integrations");
  process.exit(1);
}

const profiles =
  process.argv.slice(2).length > 0
    ? process.argv.slice(2)
    : [
        "https://www.facebook.com/zuck",
        "https://www.facebook.com/NASA",
        "https://www.facebook.com/Millyscommunitycafe",
      ];

const url =
  "https://api.apify.com/v2/acts/benthepythondev~facebook-profile-scraper/run-sync-get-dataset-items?clean=true&format=json";

const response = await fetch(url, {
  method: "POST",
  headers: {
    Authorization: `Bearer ${token}`,
    "Content-Type": "application/json",
    Accept: "application/json",
  },
  body: JSON.stringify({ profiles }),
});

if (!response.ok) {
  console.error(`HTTP ${response.status}: ${await response.text()}`);
  process.exit(1);
}

const rows = await response.json();
console.log(JSON.stringify(rows, null, 2));
