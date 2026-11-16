---
article_id: f0f75e3b7ff1727f4100
source_content_hash: 58a9adc6bc3823029645e99e5ead09c5e2af2af03f34fddfda280674c0e88978
source_summary_hash: f67daf1cbf72e7dae3d6bdc16ae9a325843cb593de57daf7f0a95758c92ddbbd
generated_at: '2026-11-16T11:21:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: fine-tuning transformed the model’s reliability, boosting accuracy
  from a 58% baseline to 85%.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:39+00:00'
  input_hash: 3deed9933e4ceb9467c7bab85910420fe2e63f02c763b52f93a30cd525a4e934
---

# FunctionGemma: Function Calling for Customized Edge Agents

The blog introduced FunctionGemma, a version of Gemma 3 270M specialized for function calling, which translates natural language into structured API actions and can summarize results in natural language. Positioned as a foundation for further fine-tuning, it can handle local offline tasks or route complex requests to larger models. Google reported that fine-tuning increased accuracy from 58% to 85% on a held-out Mobile Actions evaluation set; the article also demonstrated offline phone actions and voice commands that invoke game functions.

## Practical use

For applications with a defined set of API actions, the Mobile Actions dataset, fine-tuning guides, and edge deployment tools provide a reference for building phone-operation or custom game-control prototypes.

## Evidence and limitations

The increase from 58% to 85% came from a specific Mobile Actions evaluation and cannot establish reliability across all devices and tasks. The model's positioning emphasizes task-specific fine-tuning. Demonstrations do not establish general-purpose agent capabilities, deterministic behavior, or complete privacy protection in every deployment.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/functiongemma)
