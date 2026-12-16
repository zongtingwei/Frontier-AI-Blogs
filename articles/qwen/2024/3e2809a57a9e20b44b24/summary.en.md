---
article_id: 3e2809a57a9e20b44b24
source_content_hash: 4281ad099f273f2fceb6243480c1bc5dea7ffe9b794433381828a1f9b49192ff
source_summary_hash: 18fc5c6bc2836ed41581f6fbaa6df730be65d0fb32c0eb4cd9d1b84a9464974b
generated_at: '2026-12-16T04:25:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: capable of accepting various audio signal inputs and per- forming audio
  analysis or direct textual responses
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:25:58+00:00'
  input_hash: e51d72c50504f6c2521ea456d221b7dc315d3ccc1a1d21bb8c2c9fe03189796f
---

# Qwen2-Audio Technical Report: Training and Evaluation of a Large Audio-Language Model

Alibaba's Qwen team introduces Qwen2-Audio, an 8.2B-parameter audio-language model built on a Whisper-large-v3-initialized audio encoder and the Qwen-7B language model, which accepts various audio inputs and generates text responses to voice instructions. Audio is resampled to 16kHz, converted to 128-channel mel spectrograms, and pooled with stride two so each frame covers roughly 40ms of raw audio. Training has three stages: pretraining with natural-language prompts instead of prior hierarchical tags and more data; SFT on high-quality instruction data for joint audio-analysis and voice-chat modes without system-prompt switching; and DPO on human-labeled preference pairs to improve factuality and behavioral alignment. Across 13 datasets, without task-specific fine-tuning the model achieves 1.6%/3.6% WER on Librispeech test-clean/test-other, surpasses baselines on all seven CoVoST2 translation directions, and achieves state-of-the-art at the time on Aishell2, Fleurs-zh, VocalSound, and AIR-Bench chat (scores 7.18/6.99/6.79/6.77 on four AIR-Bench subsets, beating Gemini-1.5-pro), with case studies on speech, environmental sound, music analysis, and mixed-audio robustness.

## Practical use

Readers learn the 2024 three-stage training recipe for audio-language models (natural-language-prompt pretraining, SFT, DPO) and the dual-mode interaction design; the benchmark numbers and comparison tables support reproduction experiment design, model selection for audio understanding, and benchmark construction.

## Evidence and limitations

Results are self-reported evaluations as of the report's July 2024 release (arXiv:2407.10759); AIR-Bench was auto-scored by GPT-4, and Gemini-1.5 lacked safety filtering so about 1/5 of samples were dropped. Common Voice 15 was not evaluated zero-shot while Whisper was, making some comparisons inequitable; training data hours are shown only graphically without full details, and some compared models lack corresponding results.

[Source](https://arxiv.org/pdf/2407.10759)
