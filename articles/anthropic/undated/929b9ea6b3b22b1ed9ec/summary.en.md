---
article_id: 929b9ea6b3b22b1ed9ec
source_content_hash: e81c03ba67ba5f73fc1ff45db50024534a84e6da945cdd81aa1cfc4e78c1b325
source_summary_hash: 566191687acec1eace42103347d631619df1541c134dcbc1a1e21a24e8427005
generated_at: '2026-12-15T03:54:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Raised accuracy on its sealed holdout set from about 90% to 97%, as
  of December 2026
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:55:32+00:00'
  input_hash: cad7c0f6aecfc84ea5783df26020554d03dd2768d33dcdc1e00b0c353e7fd7f2
---

# How Doppel is building phishing defenses that repair themselves with Claude

The official case study describes how Doppel uses Claude to build a self-healing detection system: when false negatives or false positives occur, Claude diagnoses the detection failure and proposes fixes, which are screened by an independent validator and a sealed holdout test set before human review and deployment. Per official figures, detection fix turnaround dropped from days or weeks to hours, sealed holdout accuracy rose from about 90% to 97% (as of December 2026), false positives on legitimate email fell about 68% with no drop in malicious email recall. In deep-dive testing, an investigation agent traced a single unflagged URL back to more than ten targeted phishing lures.

## Practical use

Shows a concrete architecture for deploying a self-repairing detection loop in enterprise security: model selection via gold-standard datasets and sealed holdout sets, separation between the fix-proposing model and the approval step, and evaluation restricted to detection logic that cannot be altered. Also useful is the idea of choosing models by cost per completed task rather than cost per token.

## Evidence and limitations

The data comes from Doppel's self-reported official case study in a specific enterprise environment and has not been independently evaluated; the deep-dive figure reflects a single October 2026 comparison, and accuracy gains are per official reporting. Every fix still requires human review and deployment, and the blog does not provide the full statistical methodology behind the false-positive reduction metric.

[Source](https://claude.com/customers/doppel)
