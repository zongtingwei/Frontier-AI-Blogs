---
article_id: 7f5353232f4b451a60dd
source_content_hash: f402b2fbf5dae32fa5efb647bbf946d125d65fe54b0900d71533bfc7eae5d951
source_summary_hash: fadd63b49e155e6525566815d37d1a73b964bb17c937ec7c2c8f5c207b8b2301
generated_at: '2026-12-18T01:59:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a neural network decide if the word belongs to each of about 100 automatically-discovered
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:41+00:00'
  input_hash: 4a0e179a525f7cb672d8bdbf3827a272b5890e2ba958596735a4359b4aa6eb7d
---

# Discovering Types for Entity Disambiguation

OpenAI describes an entity disambiguation system that extracts candidate entities from Wikipedia internal links, uses the Wikidata knowledge graph to determine entity categories, and selects roughly 100 non-mutually-exclusive 'types' via heuristic search or evolutionary algorithms. A bidirectional LSTM is trained to predict, from context, the probability that a word belongs to each type, and Bayes' theorem is used to disambiguate between candidate entities. For data cleaning, Wikidata property graphs convert referential and metonymic links to generic meanings, reducing king's associated entities from 974 to 14 and raising queen-to-monarch links from 32 to 3553. The system reports 94.88% accuracy on CoNLL (YAGO), up from prior bests of 91.50% and 91.70%, and 90.85% on the TAC KBP 2010 challenge, up from 87.20% and 87.70%.

## Practical use

Useful for understanding the pipeline of type-based entity disambiguation: type selection (learnability scored with AUC, oracle-accuracy heuristics), training data construction (400M tokens each for English and French), and the O(N) inference design (trie lookup with ranking weighted by link frequency and the type classifier). The post includes a code link and an interactive demo of the type system.

## Evidence and limitations

Results are based on benchmark datasets as reported at the time, and the type system was discovered from a subset of about 1,000 Wikipedia articles; the blog notes that extending to all of Wikipedia for a more broadly applicable type system was not yet done. Accuracy figures are self-reported, inference does not use inter-entity coherence, and experiments are limited to English and French data.

[Source](https://openai.com/index/discovering-types-for-entity-disambiguation)
