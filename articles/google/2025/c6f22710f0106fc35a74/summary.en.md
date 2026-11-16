---
article_id: c6f22710f0106fc35a74
source_content_hash: 773ff56ce533e9fa2edc06957af42f1a202c7ec303513f293e97b81a0199c509
source_summary_hash: 47c96ea76a6ab810277e61567665766203f99446fbae0e1170683260b48ead56
generated_at: '2026-11-16T11:21:52+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Shared datasets will be used to improve and develop Google products
  and services
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:53+00:00'
  input_hash: 46ab64f80b27c9090d24734b82bfced45914f4fdc39c8a35d0d2b6f62298d7b6
---

# Google AI Studio adds interaction logging and evaluation dataset exports

The blog introduced logs and datasets in Google AI Studio: enabling project-level logging records supported GenerateContent calls from a billing-enabled Cloud project without code changes, including successful and failed requests, with access to inputs, outputs, status and tool usage. Logs could be exported as CSV or JSONL datasets for prompt refinement, offline testing and batch evaluations through the Batch API; users could also choose to share specific datasets with Google for product improvements and model training.

## Practical use

Helps trace user feedback to specific model interactions and turn real usage samples into reusable evaluation baselines for comparing model choices or application logic changes before deployment.

## Evidence and limitations

Logging itself was offered at no monetary cost wherever the Gemini API was available, but required a billing-enabled project and covered only supported calls. Dataset sharing was optional, and shared content would be used for Google product development and model improvement and training.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-studio-logs-datasets)
