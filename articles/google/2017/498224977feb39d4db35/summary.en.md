---
article_id: 498224977feb39d4db35
source_content_hash: 123be4ce05fd9affcc68804414854bf694e2207194df98261d901a5ab1241818
source_summary_hash: 4b0c7f6071f001a7c3e9c8ff8bdc7b2711fe0c192e5ba9df804ea387e449d179
generated_at: '2026-11-16T12:42:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 64 percent of Chrome traffic on Android is now protected, up from 42
  percent a year ago
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:43+00:00'
  input_hash: 39a7b767ea1a0b08cfe8150169d5a3b83d1aeb81276dfbf851eef37adf0bf90a
---

# Chrome Drives Web Migration to HTTPS by Marking Non-Encrypted Sites 'Not Secure'

The blog describes Chrome's policy of marking non-HTTPS sites as 'not secure', starting with HTTP pages that collect passwords and credit cards and extending to pages where users enter data on HTTP and all HTTP pages visited in Incognito mode. According to the Chrome Transparency Report, the HTTPS share of Chrome traffic rose sharply within a year: from 42% to 64% of Chrome traffic on Android, above 75% of Chrome traffic on both ChromeOS and Mac, and the number of top-100 sites using HTTPS by default grew from 37 to 71.

## Practical use

Shows how a browser vendor drives site-wide encryption through UI labeling, and provides concrete metrics for measuring HTTPS adoption; site developers can reference the migration resources mentioned (Let's Encrypt, setup guides).

## Evidence and limitations

All percentages refer specifically to the HTTPS share of Chrome traffic, not platform-wide web traffic; data comes from the Google Transparency Report and are 2017 self-reported figures.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/say-yes-https-chrome-secures-web-one-site-time)
