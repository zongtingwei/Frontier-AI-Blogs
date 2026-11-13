# Keeping your data safe when an AI agent clicks a link

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-28

The article explains that attackers can use prompt injection to make a model write private information into URLs, then exfiltrate it via web requests or image loads; checking domains alone is insufficient against issues like redirects. The described mitigation compares the specific URL to be visited against an independent public web index that does not touch user data. URLs already observed by the index load automatically, while unverified ones require falling back to the source or the user opening them after a warning.

## Practical use

Helps developers understand that URLs themselves are a data-exfiltration channel, and offers a reference for designing address verification and user confirmation mechanisms in automated browsing tools.

## Evidence and limitations

The mechanism only addresses silent user-data exfiltration via URLs; it does not guarantee webpages are trustworthy or fully defend against prompt injection, and the article gives no block rate or false positive rate.

[Source](https://openai.com/index/ai-agent-link-safety)
