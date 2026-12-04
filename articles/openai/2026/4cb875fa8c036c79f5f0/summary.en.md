---
article_id: 4cb875fa8c036c79f5f0
source_content_hash: a569f91b1bfff2424be1ba7de65eb469cdb968ed033de562793a41e9b07654b5
source_summary_hash: 525113c9ba67c7459b69b8b88198202ea3603b94f790d00888811f4174e6737a
generated_at: '2026-12-04T02:21:37+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 87% of NightFalcon findings were confirmed vulnerabilities that were
  fixed
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T02:22:41+00:00'
  input_hash: 502871e73f90381ca542373ada980e93ab945b87c899db4c423e357843f67b13
---

# Intuit and OpenAI build NightFalcon to secure complex workflows

Intuit and OpenAI jointly built NightFalcon, an AI security review system based on OpenAI models (provided via Daybreak Red and Daybreak Blue). The system first maps an application's services, data, and workflows using a code graph, then uses agents to investigate business logic flaws such as authorization gaps, excessive permissions, and missing authentication; high-severity findings are re-reviewed through adversarial review. Intuit reports 87% of findings were confirmed vulnerabilities that were fixed, most commonly authorization gaps (about 3 in 10) and excessive permissions (nearly 2 in 10); the system has been open-sourced.

## Practical use

Security teams can reference its workflow review approach: code graph mapping, agent investigation, adversarial evidence review, and report generation with reproduction steps. It is open-sourced, so its ideas can be reused or contributed to, and it suits pre-release and evolving cross-service business flow security review.

## Evidence and limitations

The 87% and other figures are Intuit self-reported data, not third-party evaluation. The report offers no baseline comparisons, false positive rates, or external deployment results, and effectiveness may depend on Intuit's own business context and configuration.

[Source](https://openai.com/business/customer-stories/intuit)
