# Strengthening our defenses against distillation attacks

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-12

Anthropic describes new defenses against unauthorized distillation of Claude's reasoning: 'preserved thinking' limits context editing for new API accounts, a two-stage classifier detects and blocks requests that extract reasoning content, and accounts repeatedly attempting distillation face stricter rate limits and bans. The company reports that after the classifier launched, the reasoning tokens distillers extracted dropped to 1/10th to 1/100th of prior levels, with the combined measures estimated to reduce harvested data by roughly 90–99%. On SWE-bench Verified, a model trained on summarized reasoning scored 71.8% versus 80.4% for one trained on full reasoning; the post also cites GLM-5.3 and Moonshot Kimi as examples of distillation-related security risks.

## Practical use

Helps model developers and inference platforms understand how distillation attacks operate (passive scraping, active extraction, proxy account networks) and the deployable defenses and cost trade-offs, such as the classifier's false positive rate below 0.1% but requiring some developers to update integrations, and banned requests being billed starting September 24.

## Evidence and limitations

The effectiveness figures come from Anthropic's own platform estimates of extracted reasoning tokens and internal evaluations, i.e., company-reported results. Long-term durability is unverified; the post acknowledges it has not yet faced highly sophisticated, persistent evasion attempts, and the third-party company conduct and CAISSI assessments are the blog's own claims.

[Source](https://www.anthropic.com/news/distillation-defenses)
