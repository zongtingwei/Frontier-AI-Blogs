---
article_id: 621a51d04d384ebd1a71
source_content_hash: 83bb64dc6405bc4d667314a3d30403dbf5270f81760af63910bc42f9f6e222d1
source_summary_hash: ad7fe52ab78ab39bf357b34fe6dc66dfa9f2bf8be64872601075542139189922
generated_at: '2026-11-13T10:51:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In two of the most important evals, false positive detection and component
  tagging, Claude outperformed
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:02+00:00'
  input_hash: 6dd23ffe4c221e5ad31c4488efb6836369bd002657c4f84b3620271c07da6ed8
---

# How Semgrep delivers AI-powered code security with Claude in Amazon Bedrock

Semgrep combines deterministic code scanning with Claude's contextual analysis through Amazon Bedrock to support false positive filtering, fix suggestions, and component classification, selecting models via task-specific evaluations. The company reports 20% of security findings are flagged as ignorable, with agreement rates of 92% from users and 96% from security researchers; in two internal evaluations, Claude improved on the previously used GPT-4o by 16% and 17%. The article also covers an open-source MCP tool letting assistants call the scanner to check generated code.

## Practical use

Gives appsec teams a reference for combining static analysis with language models: building task evaluations from pre-classified alerts, incorporating project context, and empirically testing how thinking budget affects false positive judgments.

## Evidence and limitations

Improvement figures come from internal company evaluations without full disclosure of metric definitions, sample composition, or statistical uncertainty. Agreement rates are not security guarantees, and the feature set is not driven by Claude alone.

[Source](https://claude.com/customers/semgrep)
