---
article_id: 9d49b3a45bb6dcd3bc2e
source_content_hash: ee98e447fe06727618ecb4c877c276cf0fa352392e66bed62ebe6f56031c78e9
source_summary_hash: c0651985693723c7e26912b6163a8a2c913f78cc6355fa3d7a8b715b326685d5
generated_at: '2026-11-13T15:46:22+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we apply the adversarial perturbation to word embeddings
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: dacf8342440796ccf353e0aab02ccdb011b9ebe31ce2788a8df1642ab4c2e062
---

# Adversarial and Virtual Adversarial Training for Semi-Supervised Text Classification

The report applies adversarial and virtual adversarial training to text classification by adding bounded perturbations to continuous word embeddings normalized using word frequencies in unidirectional or bidirectional LSTMs pretrained as language models, avoiding direct perturbation of discrete word inputs; adversarial training uses ground-truth labels to construct perturbations that increase classification loss, while virtual adversarial training uses labeled and unlabeled examples to constrain the KL divergence between predictions before and after perturbation, estimating the perturbation direction with a second-order approximation and one power iteration. Experiments on five datasets show that virtual adversarial training reduces IMDB test error from 7.39% to 5.91%, combining both losses achieves 5.40% error on Elec and 6.68% on RCV1 with a bidirectional LSTM, and virtual adversarial training reduces error from 0.90% to 0.76% on fully supervised DBpedia; random-perturbation controls on IMDB, learning curves, and nearest-neighbor analyses of word vectors also support its regularization effect. On Rotten Tomatoes, however, virtual adversarial training alone increases error from 17.9% to 19.1%, while combined training reduces it to 16.6%; the authors suggest that the unlabeled loss overwhelms the supervised signal and explicitly state that the method aims to stabilize the classification function rather than defend against actual malicious text inputs.

## Practical use

The method offers a reference for using unlabeled corpora to improve sentiment and topic classification, while random-perturbation controls, loss combinations, and comparisons between unidirectional and bidirectional LSTMs inform regularization ablations. The Rotten Tomatoes counterexample helps examine the balance between consistency constraints and supervised signals.

## Evidence and limitations

Evidence is limited to the five reported text-classification datasets and pretrained LSTM settings, and results that were leading at the time do not establish current standing. Rotten Tomatoes uses five random splits, the proposed explanation for its performance decline is the authors’ conjecture, embedding quality is supported mainly by nearest-neighbor examples, and applications to machine translation, question answering, video, and speech are proposed directions rather than validated results.

[Source](https://arxiv.org/pdf/1605.07725)
