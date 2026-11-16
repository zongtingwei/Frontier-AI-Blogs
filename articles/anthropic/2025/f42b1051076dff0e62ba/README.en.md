# Detecting and countering malicious uses of Claude: March 2025

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-23

Anthropic's March 2025 misuse report describes four cases: an 'influence-as-a-service' operation using Claude to orchestrate over 100 social media bot accounts, deciding not only content generation but also when bots like, comment, or repost real users' posts; use of Claude to develop capabilities for scraping leaked surveillance camera credentials; a recruitment scam targeting Eastern European job seekers that used Claude to polish non-native English text in real time for credibility; and a low-skill novice using Claude to build advanced malware with facial recognition and anti-detection capabilities. The team used Clio, hierarchical summarization techniques, and classifiers to identify and ban the relevant accounts.

## Practical use

Provides concrete examples of how frontier models are misused (automated influence operation orchestration, language laundering, capability amplification) and the platform-side detection methods, useful as a reference for security defense strategies and threat intelligence.

## Evidence and limitations

Apart from the influence operation, the other cases were not confirmed to have been successfully deployed in practice, and any link between the influence operation and state-affiliated actors was unverified. The cases come from Anthropic's own monitoring systems, so representativeness is limited by its user base, and the data is company self-reported.

[Source](https://www.anthropic.com/news/detecting-and-countering-malicious-uses-of-claude-march-2025)
