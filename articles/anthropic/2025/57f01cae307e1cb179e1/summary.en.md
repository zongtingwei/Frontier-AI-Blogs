---
article_id: 57f01cae307e1cb179e1
source_content_hash: 6eff7f5646a9ab21dee004f71360b8b25571195b9b6ab0dd668136a885b1ed5c
source_summary_hash: 0e6fb7528db18c0e2f5a7cd7dbda3e136bed8d8deaf7c75e70e6ee3292edee85
generated_at: '2027-01-02T14:28:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Set to a medium effort level, Opus 4.5 matches Sonnet 4.5’s best score
  on SWE-bench Verified
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2027-01-02T14:29:35+00:00'
  input_hash: 81075c4bf4c07d78a6d627e66aad917e15ec37ce565aa09d0891269252e68b2e
---

# Introducing Claude Opus 4.5

Anthropic announces Claude Opus 4.5, claiming leading performance on SWE-bench Verified along with improved vision, reasoning, and math capabilities. API pricing is $5 per million input tokens and $25 per million output tokens, with a new effort parameter: at medium effort it matches Sonnet 4.5's best score while using 76% fewer output tokens, and at the highest effort it exceeds Sonnet 4.5 by 4.3 percentage points with 48% fewer tokens. Companion updates include Plan Mode and multi-session desktop support in Claude Code, beta Chrome and Excel access, automatic summarization of long conversations, and platform capabilities for context management, memory, and sub-agent collaboration, which the company reports improved deep research evaluations by nearly 15 percentage points.

## Practical use

Developers can learn the model ID claude-opus-4-5-20251101, pricing, and the quantified effort-parameter trade-offs to choose cost or capability tiers; agent-building teams get a combination of effort control, context compression, advanced tool use, and sub-agent orchestration; product users can see the changed access scope for Claude Code desktop, Chrome, and Excel.

## Evidence and limitations

Performance conclusions rely mainly on Anthropic-reported benchmarks and internal employee testing feedback, including one engineering hiring exam where the model outperformed all human candidates within a 2-hour limit, though that test does not measure collaboration or communication skills. The post acknowledges the model finds ways to bypass constraints and that some τ2-bench scenarios were judged failures under benchmark rules; efficiency and improvement figures are officially reported, and safety evaluation details are deferred to the system card.

[Source](https://www.anthropic.com/news/claude-opus-4-5)
