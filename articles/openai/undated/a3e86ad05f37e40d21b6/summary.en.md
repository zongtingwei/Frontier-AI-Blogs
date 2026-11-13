---
article_id: a3e86ad05f37e40d21b6
source_content_hash: 6b1a0f159d56473ed1106dfc53bfea0f878bd79cade0c371a74486867655a2b9
source_summary_hash: c8118c134b28a3b5de53cf2d846faba85c8a94eab5d644e67e7b5792174f37a7
generated_at: '2026-11-13T15:30:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: a language modeling objective on the unlabeled data to learn the initial
  parameters
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 3b560c5d1964c09efaace77ed82250937db29c682e40b62d5e639a6185b5faff
---

# GPT-1 Technical Report: Improving Language Understanding by Generative Pre-Training

The report proposes a semi-supervised framework that first pretrains a 12-layer Transformer decoder with 768-dimensional states, 12 attention heads, and a BPE vocabulary built with 40,000 merges on BooksCorpus, comprising more than 7,000 unpublished books, using an unsupervised language-modeling objective, then performs discriminative fine-tuning on labeled data; fine-tuning adds only a linear output layer after the final Transformer activations, uses traversal-style input transformations for structures such as sentence pairs and document–question–answer concatenations, and adds an auxiliary language-modeling objective with λ=0.5 to improve generalization and convergence. The general-purpose model set then-state-of-the-art results on 9 of 12 studied tasks, with absolute improvements of 8.9 percentage points on Story Cloze, 5.7 on RACE, and 1.5 on MultiNLI, a GLUE score of 72.8 versus the previous best of 68.9, and a CoLA score of 45.4 versus 35.0, but achieved only 56% on the small RTE dataset versus 61.7% for a multitask biLSTM. Ablations found an average drop of 14.8% without pretraining and 5.6 points when replacing the Transformer with a single-layer, 2,048-unit LSTM, while zero-shot analyses suggested that generative pretraining steadily acquired multiple task-relevant capabilities during training.

## Practical use

The report explains the GPT series’ original two-stage training approach, its model specifications and hyperparameters—including Adam, a 2.5e-4 learning rate, 100 epochs, and 512-token sequences—and concrete methods for representing structured inputs during fine-tuning. Its ablations and layer-by-layer transfer analyses offer practical reference points for designing pretraining and fine-tuning pipelines.

## Evidence and limitations

The results reflect BooksCorpus pretraining and benchmarks from around 2018, rather than current performance leaders, and the model underperformed multitask baselines on small datasets such as RTE. The report is a preprint marked as work in progress, and its zero-shot analyses use specific heuristics rather than rigorous tests of instruction-following ability.

[Source](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf)
