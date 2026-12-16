# Qwen2-Audio Technical Report: Training and Evaluation of a Large Audio-Language Model

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/4ddac6d6b779f567efffb06144a4a9030e8524168ca54e504e26c81767758826.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-07-15

Alibaba's Qwen team introduces Qwen2-Audio, an 8.2B-parameter audio-language model built on a Whisper-large-v3-initialized audio encoder and the Qwen-7B language model, which accepts various audio inputs and generates text responses to voice instructions. Audio is resampled to 16kHz, converted to 128-channel mel spectrograms, and pooled with stride two so each frame covers roughly 40ms of raw audio. Training has three stages: pretraining with natural-language prompts instead of prior hierarchical tags and more data; SFT on high-quality instruction data for joint audio-analysis and voice-chat modes without system-prompt switching; and DPO on human-labeled preference pairs to improve factuality and behavioral alignment. Across 13 datasets, without task-specific fine-tuning the model achieves 1.6%/3.6% WER on Librispeech test-clean/test-other, surpasses baselines on all seven CoVoST2 translation directions, and achieves state-of-the-art at the time on Aishell2, Fleurs-zh, VocalSound, and AIR-Bench chat (scores 7.18/6.99/6.79/6.77 on four AIR-Bench subsets, beating Gemini-1.5-pro), with case studies on speech, environmental sound, music analysis, and mixed-audio robustness.

## Practical use

Readers learn the 2024 three-stage training recipe for audio-language models (natural-language-prompt pretraining, SFT, DPO) and the dual-mode interaction design; the benchmark numbers and comparison tables support reproduction experiment design, model selection for audio understanding, and benchmark construction.

## Evidence and limitations

Results are self-reported evaluations as of the report's July 2024 release (arXiv:2407.10759); AIR-Bench was auto-scored by GPT-4, and Gemini-1.5 lacked safety filtering so about 1/5 of samples were dropped. Common Voice 15 was not evaluated zero-shot while Whisper was, making some comparisons inequitable; training data hours are shown only graphically without full details, and some compared models lack corresponding results.

[Source](https://arxiv.org/pdf/2407.10759)
