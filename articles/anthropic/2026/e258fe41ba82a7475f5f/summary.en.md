---
article_id: e258fe41ba82a7475f5f
source_content_hash: 7343fe93662697af76ba13d4ada36fa95dee10206de0ec21d3eee6844b51f765
source_summary_hash: c6f4008795044f189ee087142a522d89db59cb024150789dfd00d4a13a84f322
generated_at: '2026-12-13T12:40:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the number of reasoning tokens extracted by distillers is consistently
  10 to 100 times lower
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:09+00:00'
  input_hash: d64801b7a6593455aec8e562aa114f8209f30844db2e778d16ddb84a661f2e3e
---

# Strengthening our defenses against distillation attacks

Anthropic describes new defenses against unauthorized distillation of Claude's reasoning: 'preserved thinking' limits context editing for new API accounts, a two-stage classifier detects and blocks requests that extract reasoning content, and accounts repeatedly attempting distillation face stricter rate limits and bans. The company reports that after the classifier launched, the reasoning tokens distillers extracted dropped to 1/10th to 1/100th of prior levels, with the combined measures estimated to reduce harvested data by roughly 90–99%. On SWE-bench Verified, a model trained on summarized reasoning scored 71.8% versus 80.4% for one trained on full reasoning; the post also cites GLM-5.3 and Moonshot Kimi as examples of distillation-related security risks.

## Practical use

Helps model developers and inference platforms understand how distillation attacks operate (passive scraping, active extraction, proxy account networks) and the deployable defenses and cost trade-offs, such as the classifier's false positive rate below 0.1% but requiring some developers to update integrations, and banned requests being billed starting September 24.

## Evidence and limitations

The effectiveness figures come from Anthropic's own platform estimates of extracted reasoning tokens and internal evaluations, i.e., company-reported results. Long-term durability is unverified; the post acknowledges it has not yet faced highly sophisticated, persistent evasion attempts, and the third-party company conduct and CAISSI assessments are the blog's own claims.

[Source](https://www.anthropic.com/news/distillation-defenses)
