---
article_id: e23cafca5b93a90a93aa
source_content_hash: c098e49baaf215af1d2e7321a46bf8a89aa77a580fb9b2b90a7472b6852a951e
source_summary_hash: d5099df788d03b9977b461b74fc432d882e49ae0288b7ab24bff4b1f251221f6
generated_at: '2026-11-16T11:28:35+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: These patches are then routed to specialized "critique" agents, which
  act as automated peer reviewers
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:28:35+00:00'
  input_hash: 6720c90ea3583a78782fb79f67467f1f1a857bd85fb36ddc9e9f8f2420923c07
---

# Google introduces CodeMender, an AI vulnerability reward program, and SAIF 2.0

The blog described CodeMender using Gemini’s reasoning capabilities alongside fuzzing and theorem provers to analyze vulnerability root causes, generate patches, route them through specialized critique agents, and submit them for final human approval. Google also announced a dedicated AI Vulnerability Reward Program that consolidated abuse and security reward rules, while directing content safety concerns to in-product feedback. SAIF 2.0 added an agent risk map and control guidance emphasizing clearly defined human controllers, limited powers, and observable actions and planning.

## Practical use

Provides a reference for designing automated patching workflows, distinguishing vulnerability reporting from content safety feedback, and establishing agent permissions and audit requirements.

## Evidence and limitations

The article provides no quantitative evaluation of CodeMender’s repair success rate, regression rate, or improvement in time to patch. Patches still require final human approval, and framework guidance and reward programs do not themselves demonstrate that risks have been eliminated.

[Source](https://blog.google/innovation-and-ai/technology/safety-security/ai-security-frontier-strategy-tools)
