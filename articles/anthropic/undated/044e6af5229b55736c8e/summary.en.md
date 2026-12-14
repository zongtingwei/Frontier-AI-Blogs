---
article_id: 044e6af5229b55736c8e
source_content_hash: ae152e9dc09add3914050a68a18c746664ebd7b250028c1d335ca6565f82283a
source_summary_hash: baf8960f4586a00d8ec8732be48f04c166ac39dc1d0758d1f8c3b8f51f69035f
generated_at: '2026-12-14T12:42:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude "leads" 26% of Anthropic's AI R&D work.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:11+00:00'
  input_hash: 0e87e0be1961aa5d301ce7ebfcd99514b24cdfe1cccd7d8c11d7d8526f77d860
---

# Measurements for understanding the pace of AI development inside frontier labs

Anthropic presents three prototype measurement tools for tracking AI development pace: an AI R&D automation index (Anthropic R&D Automation Index, based on Epoch AI's AL0–AL5 automation levels) reporting that as of August 2026 Claude "leads" about 26% of R&D tasks with no tasks fully autonomous; agent oversight metrics (coverage, review latency, and escalation rates across roughly 30,000 internal R&D agents); and compute allocation, with a one-week sample showing about 6% of AI R&D compute going to safety work. The post also details methodology and plans for third-party evaluation.

## Practical use

Provides a reusable measurement framework and public reporting methods for external oversight of frontier AI development pace, enabling comparison of labs' automation levels, agent oversight, and safety compute share; the appendix's task catalog construction, rating, and compute classification workflows can guide similar measurements.

## Evidence and limitations

Data are Anthropic self-reported, with Claude acting as the judge for automation ratings, creating judge-model bias; the compute share is a one-week snapshot with conservative definitions and a subjective safety-versus-capabilities boundary, so it may not reflect industry-wide or long-term trends, and agent oversight covers only one internal platform.

[Source](https://www.anthropic.com/institute/measuring-pace-of-ai-development)
