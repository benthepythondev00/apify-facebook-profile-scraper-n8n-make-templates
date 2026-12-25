#!/usr/bin/env bash
set -euo pipefail

: "${APIFY_TOKEN:?Set APIFY_TOKEN from https://console.apify.com/settings/integrations}"

curl --request POST \
  --url "https://api.apify.com/v2/acts/benthepythondev~facebook-profile-scraper/run-sync-get-dataset-items?clean=true&format=json" \
  --header "Authorization: Bearer ${APIFY_TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{"profiles":["https://www.facebook.com/zuck","https://www.facebook.com/NASA","https://www.facebook.com/Millyscommunitycafe"],"maxItems":3}'
