---
article_id: f42b1051076dff0e62ba
source_content_hash: 2a2d73c3b6efbfc04d0a16576236c04d9f5995be12b981b6b03e03b484e0331f
source_summary_hash: a670ae6872873716f11f00db72b068792d08fc58e23ba97f76b3a54cac234560
generated_at: '2026-11-16T06:36:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: used Claude not just for content generation, but also to decide when
  social media bot accounts
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:37:33+00:00'
  input_hash: 7a9c5e3bd8629c60e184b8da286edca98866195b480f7b2608efbb7a9ec17940
---

# Detecting and countering malicious uses of Claude: March 2025

Anthropic's March 2025 misuse report describes four cases: an 'influence-as-a-service' operation using Claude to orchestrate over 100 social media bot accounts, deciding not only content generation but also when bots like, comment, or repost real users' posts; use of Claude to develop capabilities for scraping leaked surveillance camera credentials; a recruitment scam targeting Eastern European job seekers that used Claude to polish non-native English text in real time for credibility; and a low-skill novice using Claude to build advanced malware with facial recognition and anti-detection capabilities. The team used Clio, hierarchical summarization techniques, and classifiers to identify and ban the relevant accounts.

## Practical use

Provides concrete examples of how frontier models are misused (automated influence operation orchestration, language laundering, capability amplification) and the platform-side detection methods, useful as a reference for security defense strategies and threat intelligence.

## Evidence and limitations

Apart from the influence operation, the other cases were not confirmed to have been successfully deployed in practice, and any link between the influence operation and state-affiliated actors was unverified. The cases come from Anthropic's own monitoring systems, so representativeness is limited by its user base, and the data is company self-reported.

[Source](https://www.anthropic.com/news/detecting-and-countering-malicious-uses-of-claude-march-2025)
