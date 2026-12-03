---
article_id: 57f01cae307e1cb179e1
source_content_hash: 8771103f3a3beabc941cd96307a9beb27de46e24b83ffff1b1604f591aba78ca
source_summary_hash: c8c4e59059bb5a4815e2605bf929aca97e6b566de699a918e9cf6fe0ca8590ab
generated_at: '2026-12-03T01:54:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: simply use `claude-opus-4-5-20251101` via the [Claude API](https://platform.claude.com/docs/en/about-claude/models/overview)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:43+00:00'
  input_hash: a419c5d8ea052f632ec8d4ba5cf126a26e786eb736986307e3f7c16d63e25fae
---

# Introducing Claude Opus 4.5

Anthropic announces Claude Opus 4.5, claiming state-of-the-art results on real-world software engineering tests such as SWE-bench Verified and improvements over the previous generation in vision, reasoning, and math. Pricing is $5/$25 per million tokens with API model name claude-opus-4-5-20251101, and a new effort parameter lets medium effort match Sonnet 4.5's best SWE-bench Verified score with 76% fewer output tokens, while maximum effort exceeds it by 4.3 percentage points using 48% fewer tokens. The post also reports the model outperforming all human candidates on an internal engineering exam, improved prompt-injection resistance, and product updates including Claude Code desktop, Plan Mode, Claude for Chrome, and expanded Excel support.

## Practical use

Developers can learn Opus 4.5's pricing, API usage, effort parameter, and context management to weigh cost against performance; enterprise users can learn about Excel, Chrome, and desktop integrations plus relaxed usage limits.

## Evidence and limitations

Benchmark and internal exam results are Anthropic self-reported without third-party replication; claims like 'best model' and 'strongest alignment' are official statements, and a tau2-bench creative problem-solving example judged as a failure is officially framed as an advantage. Product features and usage limits reflect the announcement and may change.

[Source](https://www.anthropic.com/news/claude-opus-4-5)
