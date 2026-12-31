---
article_id: 3f54a3cc302b74ef7b10
source_content_hash: 7059f486254ca1c5dde1aaa80ebf8c91027c60b1fbc771a215d205216b49b5ad
source_summary_hash: 5d67c05373488e1f6127c254412bc8831d456fe9dee8e9b37cc4fd543952f308
generated_at: '2026-12-31T05:26:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: These neurons generally detect harmful text better than keyword or
  similarity search, though usually less well than classifiers
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:27:54+00:00'
  input_hash: 1f65ddd931ce94d792ee8d8463ea8f69f8acb2fc4da31e7e465efddc1c6b95b6
---

# Returning to the neuron basis for interpretability, part 2: Using neurons for safety applications

The blog describes selecting MLP neurons in open-weight models (mainly Llama-3.1-8B-Instruct) using only activation descriptions, J-lens readouts, and weight changes, without training or labels. Label-free neuron detectors reach AUROC 0.903 on AxBench concept detection, beating text search and sparse autoencoder baselines; zero-shot safety classification beats text search on 11 of 16 benchmarks and matches a linear probe trained on 400 labels on 4; readout-selected neurons elicit the target behavior 21% of the time, comparable to trained steering vectors. Comparing fine-tuned to base models, a readout-informed auditor correctly named hidden behavior in 75% of 58 blind audits of LoRA adapters with hidden behaviors (vs 40% from outputs alone); neuron voting located backdoor trigger words from weights, placing on average 54% of triggers in the top 50 across 74 backdoored models. Of 23 WMDP-cyber unlearning checkpoints, 14 still ranked the correct answer first under cloze scoring, suggesting most methods act like backdoors that inject perturbations on cyber-text triggers rather than genuinely removing knowledge.

## Practical use

Provides concrete methods (neuron voting, contribution recovery) and quantitative results for building zero-shot detectors for new harm categories without labels, auditing fine-tuned models for backdoors and hidden behaviors from weights alone, and testing whether unlearning methods truly delete knowledge or merely conceal it.

## Evidence and limitations

Results are limited to the open-weight models and short fine-tunes/LoRA models tested, without longer training like full post-training; neuron selection did not check activations on harmless same-topic text, and zero-shot probes clearly trail the 40-label probe on WMDP-cyber news-style text (AUROC 0.49 vs 0.95). Some audit conclusions have low confidence, and the unlearning findings apply only to the checkpoints examined—research reference rather than validated deployment.

[Source](https://alignment.anthropic.com/2026/neuron-basis-applications)
