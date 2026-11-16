---
article_id: c07d5ff743c29c4747b5
source_content_hash: 7fdef15b0aea9aa362dc10f88f2455ca8e461e26c747212b6ca335dbe57835ac
source_summary_hash: 186ff88bd0b3553a97aacf931a0b7916957fe049fdf58c67768c3457258e4822
generated_at: '2026-11-16T15:51:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: advances the state of the art in 30 of 32 of these benchmarks — notably
  being the first model to achieve
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:43+00:00'
  input_hash: 0597a5fe12359cb2ae2ab792cca764bc05f4a05c0900ad67a62cab2edaf8ce5a
---

# Gemini 1.0 Technical Report: Multimodal Model Family Ultra, Pro, and Nano

The report introduces Google's Gemini 1.0 multimodal model family, based on Transformer decoders with 32K context, jointly pretrained on image, audio, video, and text data. It comes in three sizes: Ultra for highly complex tasks, Pro balancing performance and deployment, and Nano (1.8B/3.25B, distilled and 4-bit quantized for on-device use). Training used TPUv4/TPUv5e, with redundant in-memory replicas and deterministic infrastructure raising goodput on the largest training jobs from 85% to 97%. Evaluations showed Gemini Ultra set then-best results on 30 of 32 benchmarks, scoring 90.04% on MMLU (chain-of-thought sampling with uncertainty routing) as the first human-expert-level model, 62.4% on MMMU, and then-best scores across 9 image, 6 video, and 5 speech benchmarks. Post-training included SFT, reward models, and RLHF, distinguishing Apps variants for Gemini/Gemini Advanced from API variants for AI Studio and Cloud Vertex AI; the report also covers factuality mitigations, instruction following, tool use, multilinguality (WMT23 average BLEURT 74.4), and responsible deployment processes including impact assessment, safety policies, red teaming, and dangerous capability evaluation.

## Practical use

Useful for understanding the positioning and architecture of the three Gemini 1.0 sizes, TPU training infrastructure and goodput optimization, per-benchmark scores and evaluation setups (including prompting and data decontamination), and Google's post-training and safety evaluation processes; it serves as a reference for writing model cards and technical reports.

## Evidence and limitations

Results are Google self-reported; some comparisons were collected via APIs in November 2023, and some benchmarks suffered contamination (the report concedes HellaSwag was affected and reports only decontaminated 10-shot results). The high MMLU score relies on a specific uncertainty-routed sampling strategy; image benchmarks mostly compare zero-shot against fine-tuned models under unequal conditions; audio was not evaluated for Ultra; Nano clearly trails larger models; all numbers reflect the model version at publication.

[Source](https://storage.googleapis.com/deepmind-media/gemini/gemini_1_report.pdf)
