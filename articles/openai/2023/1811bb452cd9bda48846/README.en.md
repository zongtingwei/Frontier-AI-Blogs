# March 20 ChatGPT outage: Here's what happened

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-03-24

OpenAI explains that ChatGPT went down on March 20 due to a bug in the open-source redis-py library, which left residual data in connections after cancellation under Asyncio. Some active users may have seen other users' chat titles or first messages in new sessions, and the same bug may have exposed the name, email, payment address, card type, last four digits and expiry of 1.2% of ChatGPT Plus subscribers active during a specific 9-hour window (1–10 AM Pacific time); full card numbers were not leaked. The bug has been patched, service and history features restored, and affected users notified.

## Practical use

Provides the specific cause, the criteria for assessing exposure (e.g., opening the subscription confirmation email or clicking 'Manage my subscription' in the given time window), and OpenAI's remediation steps — useful as a reference for diagnosing similar Redis Cluster cache cross-contamination issues.

## Evidence and limitations

OpenAI believes very few users actually had data exposed, and it is unconfirmed whether similar incidents occurred before March 20. The exposure risk applied only to Plus subscribers active in the specific window, not all users.

[Source](https://openai.com/index/march-20-chatgpt-outage)
