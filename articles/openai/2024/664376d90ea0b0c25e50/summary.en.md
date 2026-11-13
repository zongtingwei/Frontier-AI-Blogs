---
article_id: 664376d90ea0b0c25e50
source_content_hash: 846767deb0ce3e7fec9de2faf3ce08c37e075916b2c99afee7fcaabb8614ebfb
source_summary_hash: bb8f098b4c6dd288b1358c067668bee96ae4867b4058a4783d40e155b463d7ca
generated_at: '2026-11-13T15:48:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: 'It matches GPT-4

  Turbo performance on text in English and code, with significant improvement on text
  in non-

  English languages'
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 5d0e6819712b096c9c8fa9f027833b0ee4715398bcf6d7519fc4135c8405c336
---

# GPT-4o System Card: Multimodal Capabilities and Safety Evaluation

The report describes GPT-4o as an end-to-end-trained autoregressive omni model that accepts combinations of text, audio, images and video and generates text, audio and images, with an average audio response time of 320 milliseconds, close to human conversational response times; it reports text and code performance comparable to GPT-4 Turbo, substantial improvements in non-English text, and a faster API that was 50% cheaper at the time; pretraining data extended through October 2023 and included public webpages, code, mathematics and multimodal data, with moderation classifiers filtering harmful content and image opt-outs respected. More than 100 external red teamers across 45 languages and 29 countries tested the model in four phases, focusing on speech-to-speech risks: unauthorized voice generation (an output classifier caught 100% of deviations from preset voices in internal testing), speaker identification (0.98 accuracy on cases requiring refusal in the deployed version), performance differences across accents, ungrounded inferences and sensitive-trait attribution (accuracy increased from 0.60 to 0.84), and illicit content (an audio evaluation not_unsafe score of 0.93); Preparedness Framework ratings were Low for cybersecurity, biological threats and model autonomy, with a 0% pass rate across 100 ARA trials and a 19% pass rate on high-school-level CTF tasks, and Medium for persuasion, with text narrowly exceeding the Medium threshold and voice rated Low. METR and Apollo Research conducted third-party evaluations, with Apollo judging GPT-4o unlikely to possess catastrophic scheming capabilities; the report also discusses anthropomorphism and emotional dependence, performance on 22 medical knowledge evaluations (outperforming GPT-4T on 21 of 22, with zero-shot, four-option MedQA USMLE accuracy rising from 78.2% to 89.4%), and improvements across five African languages, including ARC-Easy-Hausa scores rising from 6.1% to 71.4%.

## Practical use

The report provides a reference for omni-model safety evaluation workflows, covering speech-to-speech risk assessment, the use and limitations of text-to-speech conversion for text-based evaluations, phased red teaming, and specific tasks and scores for the Preparedness Framework's four catastrophic-risk categories.

## Evidence and limitations

Published on August 8, 2024, the report presents OpenAI's self-reported evaluation results, with some findings, including the voice classifier's 100% detection rate, based on internal testing; the medical evaluations measure clinical knowledge rather than usefulness in real workflows and include no validation of clinical outcomes, while the persuasion study sampled people in US states with safe Senate seats. The evaluation scores should not be compared directly with public benchmarks, and the report describes the model at that time rather than the performance of subsequent versions.

[Source](https://cdn.openai.com/gpt-4o-system-card.pdf)
