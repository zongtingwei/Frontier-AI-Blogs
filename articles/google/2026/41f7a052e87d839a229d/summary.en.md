---
article_id: 41f7a052e87d839a229d
source_content_hash: ade7e89e550b41256c9bdfcce727da5325520d0300c7beba7da8cae093a582ff
source_summary_hash: fe5e3143bba73e0c230d958d30e394e1bd9234abd295247c06a57d8cff0d5343
generated_at: '2026-11-16T11:21:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: All models natively process video and images, supporting variable resolutions
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:36+00:00'
  input_hash: 1728efabdf805f363890d9e7949f9a15cba446ba524b9c71388bd50d71876909
---

# Gemma 4 open models: four sizes, multimodality and local deployment

The blog introduced Gemma 4 under the Apache 2.0 license in E2B, E4B, 26B MoE and 31B Dense variants; Google reported that the latter two ranked sixth and third, respectively, among open models on the Arena text leaderboard at the time. All variants supported images, video, function calling and structured JSON, while the edge variants additionally supported audio input, with context windows of 128K for edge models and up to 256K for larger models. The 26B model activated 3.8 billion parameters per inference, and the larger models' unquantized bfloat16 weights could fit on a single 80GB H100.

## Practical use

The article helps compare edge and workstation deployment options by context length, audio-input requirements and GPU memory, while its license, weight sources and tool ecosystem provide references for local inference or task-specific fine-tuning.

## Evidence and limitations

Leaderboard positions were a snapshot, and performance and near-zero-latency statements were official claims; the article text did not present full evaluation conditions. BgGPT and Cell2Sentence-Scale were previous customization examples, not validation results for Gemma 4, and the mention of cancer therapy provided no evidence of clinical efficacy.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4)
