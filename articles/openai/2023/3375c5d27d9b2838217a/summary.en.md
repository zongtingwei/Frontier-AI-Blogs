---
article_id: 3375c5d27d9b2838217a
source_content_hash: c827ba80c3c72b2feece7285b751fdeb8d67bb7c3f72b1c8d07dd50322e85907
source_summary_hash: 00f4fa19a2eef74523956f3a2447245dce24ab1913c65ee24a62c27048bd0942
generated_at: '2026-11-13T10:51:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT‑4 is a large multimodal model (accepting image and text inputs,
  emitting text outputs)
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:58+00:00'
  input_hash: ddd776a85328604d3c9c2f3cb4908b2ae25da3806a7be93b32e2e3411c4d25ce
---

# GPT-4: Multimodal Capabilities, Evaluations, and Safety Research

The article describes GPT-4, a large multimodal model that accepts image and text inputs and emits text outputs, and reports its performance on simulated exams, multilingual and machine learning benchmarks, including roughly the top 10% of test-takers on a simulated bar exam. It covers reinforcement learning from human feedback, safety reward signals, expert adversarial testing, and methods for predicting some loss and code task performance from smaller training runs. At the time, text capabilities were being rolled out gradually while image input access remained limited, and OpenAI Evals was released for developers to build evaluations.

## Practical use

Useful for understanding GPT-4's capability evidence, the division between pretraining and post-training, and how task-based evaluations can track model versions and application performance.

## Evidence and limitations

Benchmark scores do not equate to general human-level ability, and some exam questions had appeared in training data. The model still carries hallucination, reasoning error, bias, and jailbreak risks, and the scaling predictions only cover the measured metrics.

[Source](https://openai.com/index/gpt-4-research)
