---
article_id: 1811bb452cd9bda48846
source_content_hash: d5438e1b0bb7b3b2cdb5f2c255ad7cfb7024193486c02c5fb338b6726c278003
source_summary_hash: d0f50ded70d0783fb335c8ca9063e79e4d9677b65f154d3341489467f16f1213
generated_at: '2026-12-18T02:48:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a bug in an open-source library which allowed some users to see titles
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:52+00:00'
  input_hash: a3ec97211c07ceebbfd7850a04c52d28171d1125f7f4c8bba84e43fcee71c5a1
---

# March 20 ChatGPT outage: Here's what happened

OpenAI explains that ChatGPT went down on March 20 due to a bug in the open-source redis-py library, which left residual data in connections after cancellation under Asyncio. Some active users may have seen other users' chat titles or first messages in new sessions, and the same bug may have exposed the name, email, payment address, card type, last four digits and expiry of 1.2% of ChatGPT Plus subscribers active during a specific 9-hour window (1–10 AM Pacific time); full card numbers were not leaked. The bug has been patched, service and history features restored, and affected users notified.

## Practical use

Provides the specific cause, the criteria for assessing exposure (e.g., opening the subscription confirmation email or clicking 'Manage my subscription' in the given time window), and OpenAI's remediation steps — useful as a reference for diagnosing similar Redis Cluster cache cross-contamination issues.

## Evidence and limitations

OpenAI believes very few users actually had data exposed, and it is unconfirmed whether similar incidents occurred before March 20. The exposure risk applied only to Plus subscribers active in the specific window, not all users.

[Source](https://openai.com/index/march-20-chatgpt-outage)
