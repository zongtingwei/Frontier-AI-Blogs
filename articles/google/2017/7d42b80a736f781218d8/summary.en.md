---
article_id: 7d42b80a736f781218d8
source_content_hash: b95422ff8e42c77475d13edcf23a349b1d0b85c85b51293da5ca8cbbbd854634
source_summary_hash: 12ea9b6061823abea231822e76497ce330563f08ef92fb65a5f9d210c2067f8c
generated_at: '2026-11-16T15:50:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our algorithm improves one-shot accuracy on ImageNet from 87.6% to
  93.2% and from 88.0% to 93.8% on Omniglot
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:52+00:00'
  input_hash: 06c9df68c521b44ca7e427a22401c9dd1bbb1d73a08088c2037c11089b0fa651
---

# Matching Networks for One Shot Learning

A Google DeepMind technical report (arXiv:1606.04080) proposes Matching Networks, framing one-shot learning as a set-to-set mapping: given a small labeled support set and an unlabeled sample, a softmax attention over cosine distances outputs the label prediction, formally unifying KDE and kNN approaches. The embedding functions f and g can be conditioned on the whole support set via Full Context Embeddings (a bidirectional LSTM and an attLSTM with read-attention). Training uses episodic meta-learning under the principle that training and test conditions must match, sampling class sets, support sets and batches (e.g., 5-way 1-shot) from a task distribution. Evaluation spans Omniglot, ImageNet (rand, dogs, and the newly proposed miniImageNet), and Penn Treebank: Omniglot 20-way 1-shot improves from 88.0% to 93.8%, miniImageNet 5-way 1-shot reaches 46.6% (with FCE and fine-tuning), and randImageNet 5-way 1-shot improves from an Inception baseline of 87.6% to 93.2%; however, dogsImageNet gives 58.8% versus the baseline's 59.8%, and on the language task accuracy is roughly half the LSTM-LM oracle ceiling (38.2% at k=3 vs 72.8%).

## Practical use

Useful for understanding model design and training strategies of early few-shot/meta-learning methods, including the attention matching formula, FCE architecture details, and the definitions and class splits of benchmarks like miniImageNet; suitable for reproduction comparisons or teaching the combination of non-parametric memory and metric learning.

## Evidence and limitations

The report notes that per-gradient-update compute cost grows as the support set enlarges, and performance drops about 1% on fine-grained labels (dogsImageNet), which the authors attribute to the sampling strategy not being tailored to fine-grained label sets. Language-task results lag far behind a fully trained LSTM-LM (the model uses only a simple encoder), FCE gave no clear improvement on Omniglot, and all numbers are experimental values as of the report's publication.

[Source](https://arxiv.org/pdf/1606.04080)
