---
article_id: 62418d127790b985ed24
source_content_hash: adc1c70b5dcdf48629b91099a4ce0b6388cc0f1378bab0942b68a7923a35d606
source_summary_hash: 200db7c6c704f88e6e624406b805e6e0e0f5490f24a0d3b538cc2daa12d3c229
generated_at: '2026-12-03T02:39:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It matches GPT-4 Turbo performance on text in English and code, with
  significant improvement
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T02:39:06+00:00'
  input_hash: 7fc005ee599cdf469584aed8351c66bbafda80875403515dea0b3fbb9fd24224
---

# GPT-4o System Card: Capability and Safety Evaluation Report for a Multimodal Model

The report describes GPT-4o as an end-to-end trained, autoregressive omni-modal model that accepts text, audio, image, and video input and generates text, audio, and image output. Audio response is as fast as 232 ms (average 320 ms); text and code performance matches GPT-4 Turbo, non-English text improved significantly, and API prices dropped 50%. Pretraining data cutoff is October 2023. OpenAI ran over 100 external red teamers (45 languages, 29 countries) in four phases, used Voice Engine to convert text evaluations into audio evaluations, and applied post-training mitigations for risks including unauthorized voice generation, speaker identification, unfounded inference and sensitive attribute attribution, and disallowed content. Voice output classifier precision was about 0.95-0.96 with recall 1.0; speaker identification refusal accuracy rose from 0.83 to 0.98; UGI/STA accuracy rose from 0.60 to 0.84. Under the Preparedness Framework, GPT-4o was rated overall medium risk, with persuasion borderline medium and cybersecurity, CBRN, and model autonomy low; CTF task completion was 19% (high school category), and autonomous replication (ARA) scored 0% over 100 trials. Third-party evaluations by METR and Apollo Research found no significant autonomous capability gains or catastrophic scheming risk.

## Practical use

Useful for understanding safety evaluation methods for omni-modal models (TTS-converted audio evaluation, red teaming process, classifier mitigations) and the rationale behind Preparedness Framework risk ratings across four categories; the concrete audio-risk evaluation numbers serve as benchmarks for safety research.

## Evidence and limitations

All results are OpenAI self-reported evaluations from the August 2024 release. The persuasion study sampled about 3,800 participants in US secure Senate states with near-zero effect sizes a week later; medical evaluations tested only clinical knowledge and do not reflect real workflows, with some benchmarks saturated; audio evaluation relies on TTS and may not cover real-world accents and noise distributions.

[Source](https://arxiv.org/pdf/2410.21276)
