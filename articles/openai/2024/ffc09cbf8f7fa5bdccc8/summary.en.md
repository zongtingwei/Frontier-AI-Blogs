---
article_id: ffc09cbf8f7fa5bdccc8
source_content_hash: 4b68999f3d99413aea5ecaabf290a9a53b1f7ed0a33cca6377bf326bb7bd1a09
source_summary_hash: 88558c11d7d8a8d3104973ff8c4fb26d82ad7ceb95bc8957b814179b8a21fff3
generated_at: '2026-11-13T15:45:20+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Our model trained with the instruction hierarchy has substantially
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:47:01+00:00'
  input_hash: 283e7dc88efecc96cecb37ee84838448de035689cba77ed754275c41780ef129
---

# The Instruction Hierarchy: Training Language Models to Prioritize Privileged Instructions

The report proposes an instruction hierarchy that prioritizes system messages over user messages when instructions conflict and limits the authority of third-party content; training uses context synthesis to distribute compatible compound requests across hierarchy levels and context ignorance to produce answers as though conflicting content were absent, combining these examples with general-capability data for supervised fine-tuning and RLHF of GPT-3.5 Turbo. Compared with a baseline trained only on capability data, official evaluations showed robustness against system-message extraction increasing from 32.8% to 95.9% and against indirect injection through browsing results from 77.5% to 85.0%, with generalization to attack types deliberately excluded from hierarchy training, including an increase from 37.4% to 71.2% on one ChatGPT jailbreak test set, while general knowledge and language benchmarks remained broadly comparable. Some benign requests faced more overrefusal: compliance fell from 85.2% to 75.0% for basic questions about system messages and from 83.1% to 60.4% for benign requests resembling jailbreaks, so the report presents the method as training for improved controllability without demonstrating resistance to strong adversarial attacks or safety for high-risk agent applications.

## Practical use

The study offers training and evaluation methods for assistants exposed to webpages and tool outputs: organize instructions by source, construct both compatible and conflicting examples, and test attack resistance alongside benign-request compliance to avoid improving safety scores merely by refusing more requests.

## Evidence and limitations

Experiments focused on text and GPT-3.5 Turbo, with some metrics relying on GPT-4 judges and synthetic or game-like attack data. This version trained the model to ignore instructions in browsing and tool content without specifying how to handle legitimate instructions within that content; multimodal defenses, reliability under stronger attacks, and suitability for high-risk deployment remain open questions.

[Source](https://arxiv.org/pdf/2404.13208)
