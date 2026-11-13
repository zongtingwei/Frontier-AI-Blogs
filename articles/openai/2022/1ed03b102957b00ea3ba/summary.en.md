---
article_id: 1ed03b102957b00ea3ba
source_content_hash: fc7fb3018662d549df61c6dcc49c0e214a880594384f1f9bff6236a22d290584
source_summary_hash: fc4eae0c3519b29bed5c1ea04df5c9c15f352eb03f6c62a60094da5d36118dac
generated_at: '2026-11-13T15:45:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We show that a GPT-3 model can learn to express uncertainty about its
  own answers in
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: d9305e4b32975fe58bc981bd65627e89aa7a8e892c2d17e964e348a4a2462838
---

# Training GPT-3 to Express Calibrated Uncertainty in Natural Language

The report studies how a 175-billion-parameter GPT-3 model can express the probability that its answers are correct through percentages or confidence categories, using CalibratedMath's 21 arithmetic task types; it fixes the model's zero-shot answers, uses each subtask's empirical accuracy as supervision, constructs roughly 10,000 training examples, and stops training after about 2,700 examples based on per-question probability error on the training set, focusing on confidence calibration rather than improved answer accuracy. After training on addition- and subtraction-related tasks, numerical confidence achieved a mean squared error of 0.220 on the multiple-answer test set, compared with 0.374 for zero-shot answer probabilities, 0.337 for fine-tuned indirect probabilities, and 0.341 for a constant baseline, but its error of 0.155 on multiplication and division was only close to the constant baseline's 0.153 and worse than both output-probability methods, showing that its advantage depended on the type of distribution shift. With output-token-probability-weighted decoding, 50 random in-context examples yielded calibration close to the fine-tuned model, while heuristic controls and linear probes of embeddings provided preliminary evidence that the model used existing uncertainty-related features, without establishing generalization to other subjects or long-form question answering.

## Practical use

The study provides training and evaluation methods for question-answering systems that output confidence directly, especially when multiple answers are correct and answer-string probabilities are difficult to use as confidence measures. It also illustrates how mean squared error and binned calibration error can separately examine probability-prediction quality and calibration.

## Evidence and limitations

Evidence mainly concerns arithmetic tasks in a single GPT-3 model, with task shifts limited to related content and formats; subtask-average accuracy is not an ideal per-question label, and the model remained underconfident on the multiple-answer test set. Mean squared error reflects both calibration and predictive sharpness, the few-shot experiments used token probabilities and therefore cannot be described as entirely independent of logits, and embeddings came from a model fine-tuned for semantic similarity, leaving interpretations of latent uncertainty representations and honesty preliminary.

[Source](https://arxiv.org/pdf/2205.14334)
