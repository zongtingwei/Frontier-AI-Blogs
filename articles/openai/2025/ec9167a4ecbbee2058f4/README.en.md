# What to know about a recent Mixpanel security incident

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-26

OpenAI disclosed that third-party analytics service Mixpanel experienced unauthorized access affecting some API users and a small number of ChatGPT users who had submitted help-center tickets or logged into the developer platform, potentially exposing analytics data such as names, emails, approximate location, and device information. OpenAI stated the incident did not breach its own systems and that chat content, API requests and usage data, passwords, keys, and payment information were not affected; it stopped using Mixpanel, notified affected users, and advised vigilance against phishing and social engineering.

## Practical use

Helps users distinguish leaks of identity and analytics metadata from leaks of account credentials, and understand why official advice focuses on phishing precautions and multi-factor authentication.

## Evidence and limitations

The scope and unaffected data are based on official investigation statements and cannot substitute for individual notifications; the article says no password resets or key rotations are needed because of this incident.

[Source](https://openai.com/index/mixpanel-incident)
