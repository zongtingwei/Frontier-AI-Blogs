---
article_id: 3f54a3cc302b74ef7b10
source_content_hash: 86eeac532a38931c7eec125dfe274f9182a06f363a3038d3097f33d77e5670b5
source_summary_hash: 8c6c7c8c1621e1df1634e57cd8602098dcbb5e47f0c0ce1aec8875f0f95aa142
generated_at: '2026-11-24T06:04:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we select neurons by what makes them fire and what they contribute
  to a model’s output
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:05:40+00:00'
  input_hash: 05224bb8b53e20d2e3288823e4fdf684743e7c6d5d59bd5896470ad3587208f4
---

# Returning to the Neuron Basis for Interpretability, Part 2: Using Neurons for Safety Applications

An Anthropic blog post describes using MLP neurons directly in open-weight models, with no extra training or labeling, as detection and steering tools. Neurons reached AUROC 0.903 on concept detection, outperforming text search and sparse autoencoder baselines; zero-shot neuron probes beat text search on most of 16 safety benchmarks, sometimes approaching probes trained on labeled data, and neuron steering matched trained steering vectors (21% elicitation rate). Comparing neurons between fine-tuned and base models enabled blind auditing (75% accuracy vs 40% from outputs alone), and 14 of 23 WMDP-cyber unlearning checkpoints still ranked the correct answer first under cloze scoring, suggesting most unlearning methods conceal rather than delete knowledge.

## Practical use

Shows how label-free interpretability can support rapid response to new harm categories, auditing backdoor trigger words in fine-tuned models, and assessing whether unlearning truly removes knowledge, with concrete experimental data and baselines for concept detection, safety classification, model auditing, and unlearning checkpoint analysis.

## Evidence and limitations

Results come mainly from short fine-tunes and LoRA on open models like Llama-3.1-8B-Instruct, not full post-training. Neuron selection relies on Claude reading descriptions and readouts, activations on benign same-topic text could not be checked, zero-shot probes lagged clearly on WMDP-cyber safety news (AUROC 0.49 vs 0.95 with 40 labels), and the unlearning conclusion covers only the 23 checkpoints examined.

[Source](https://alignment.anthropic.com/2026/neuron-basis-applications)
