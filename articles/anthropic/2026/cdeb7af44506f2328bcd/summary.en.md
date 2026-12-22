---
article_id: cdeb7af44506f2328bcd
source_content_hash: 7161470b55f42173b1205cd45a9a55305899ab1b27014e1c88810a4546af02cd
source_summary_hash: e31f13dd281183f3a7a621827c34fdef373f52f527cc6a59cf5078b49a3d681c
generated_at: '2026-12-22T05:58:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: delayed our next major pretraining run by at least six weeks, primarily
  to improve
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:51+00:00'
  input_hash: 79c17dd4e73ff9969dda40b822109d27c912c5c1f8f2445846a177d6133f9dd2
---

# AI R&D Risk Update: December 2026

Anthropic's December 10, 2026 report announces that internal Model 7 crossed its Responsible Scaling Policy threshold for AI-accelerated R&D in critical domains, meaning capability progress is accelerating relative to historical rates in ways largely attributable to AI assistance. The main evidence is a trend change in the internal AECI capability index: after adopting internal release dates and improvement methods, the estimated slope increase is 2.17x (95% CI 1.74x–2.67x), with the trend inflection around October 2025; some other internal metrics show over 2x, with high interpretive uncertainty. On attribution, researcher interviews indicate clear acceleration (roughly 2x or higher) in implementation and experimental work since 2026, while the initial 2025 acceleration was mainly attributed to non-AI factors; informal surveys suggest an average 12x speedup, which the report considers a significant overestimate. The model cannot fully replace researchers, though early signs of end-to-end autonomous research contributions exist that are not yet the main driver of progress. Given that model weight security cannot withstand the strongest threat actors, the report sets misuse catastrophe risk at "uncertain" rather than "low" and takes measures: delaying the next major pretraining run at least six weeks (November 2026 to January 2027), a 14-day waiting period before using new frontier models for capability research, reassigning dozens of technical staff to alignment and safety projects, deploying Model 7 on restricted clusters, and internal agent monitoring and sandboxing. Four of five Frontier Safety Roadmap objectives are complete, but the "comprehensive monitoring" alignment sub-goal is not, and the report acknowledges current safety practices fall short of its own industry-wide safety recommendations.

## Practical use

Shows how a frontier lab operationalizes an RSP-style threshold using internal metrics like AECI and researcher interviews, how it structures and delays risk decisions, and the concrete design and limits of mitigations such as weight security, pretraining delays, and internal agent monitoring—a useful reference case for evaluating the actual execution of such safety frameworks.

## Evidence and limitations

Much core evidence is heavily redacted; AECI methodological choices strongly affect the estimate (link-function changes shift it between 1.1x and 4.0x, and excluding early computer-use scores drops it from 2.17x to 1.78x), and benchmarks poorly discriminate frontier models; interview coverage is uneven and only through September 2026. All conclusions are Anthropic's self-reported internal estimates and judgments with no independent verification (except partially independent METR evaluations), and do not constitute external confirmation of model capability or risk.

[Source](https://assets.claude.com/5138206ba4bff1f425c849a6198b806a4d962ad5.pdf)
