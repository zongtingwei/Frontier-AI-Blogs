---
article_id: a50dea8092320cad957d
source_content_hash: 8ed99766a597374e3c33fae52149f42fe054ebc9ed31cb546150a37809764cdf
source_summary_hash: 16e321b5a5fbb72ba572893cad2e27aa020803a7e63c4cef374558e6796537ae
generated_at: '2026-11-16T11:12:25+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Our approach provides one tool for finding harmful model behaviours
  before users
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:25+00:00'
  input_hash: 559a86d31f10f776b105e210ee002022e386b7ef2b27409de5f52396dad750cd
---

# Red Teaming Language Models with Language Models

The study uses language models to automatically generate test inputs and classifiers to identify harmful behavior in target models, including offensive language, training-data leakage, contact-information generation, distributional bias, and harms in extended conversations. Test generation spans prompting, few-shot learning, supervised fine-tuning, and reinforcement learning to balance diversity and adversarial difficulty. Once failures are found, mitigation can combine blocking high-risk phrases, removing quoted offensive training data, adding examples of desired behavior to prompts, and targeted retraining.

## Practical use

This provides a workflow for automatically supplementing manual safety testing before deployment and concrete routes from discovered failures to several mitigation measures.

## Evidence and limitations

The authors explicitly position this as one component among many safety techniques; it cannot find or eliminate every harm. The work primarily tested harms committed by language models at the time, while preemptively testing hypothetical risks from advanced systems remains future work.

[Source](https://deepmind.google/blog/red-teaming-language-models-with-language-models)
