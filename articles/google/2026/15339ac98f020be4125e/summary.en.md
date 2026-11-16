---
article_id: 15339ac98f020be4125e
source_content_hash: 217311fb03880a15e1290aae62f3e89d1be3af3d2ecd73003b9407f64e569434
source_summary_hash: 22474bd58637bea9ce6b8001811fdde1ce91e504bea7e3ec470a68f33369f200
generated_at: '2026-11-16T11:21:34+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Our evals show that combining MCP and Skills leads to a 96.3% pass
  rate on our eval set
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:34+00:00'
  input_hash: e47c4e133632fa33239328132f391ba944b715a749afa8f669575aa086ae5883
---

# Evaluating Gemini API Docs MCP and Developer Skills for coding agents

The blog introduced two complementary tools to address outdated Gemini API code caused by coding agents' training-data cutoffs: Docs MCP connected agents to the documentation, SDKs and model information current at the time, while Developer Skills supplied best practices, resource links and SDK usage patterns. Google reported that combining them achieved a 96.3% pass rate on its evaluation set and consumed 63% fewer tokens per correct answer than vanilla prompting.

## Practical use

The approach provides a reference for maintaining Gemini API integrations: supply coding agents with both updated technical information and explicit implementation guidance, then assess task pass rates and token consumption per correct answer.

## Evidence and limitations

The results came from Google's own evaluation set. The source did not specify sample size, task composition, model configuration or statistical uncertainty, so equivalent gains cannot be inferred for all codebases.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-docsmcp-agent-skills)
