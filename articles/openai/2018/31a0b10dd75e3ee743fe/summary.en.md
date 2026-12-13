---
article_id: 31a0b10dd75e3ee743fe
source_content_hash: 393ba22787f02ed66151a0418023d3c3215329e6971727a7b2e1bbf706df8a65
source_summary_hash: 74fca3b046ccabe3c70fa15fbecbb4f44db85f264c88983251be5e7a82660ffc
generated_at: '2026-12-13T13:06:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it outperforms all existing solutions by a wide margin, including approaches
  that rely on a human-designed type sys-
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:07:05+00:00'
  input_hash: c30ba49779719f9e84b65e27391333c7d784ac1bab25ea03f347f8f4954b50a9
---

# DeepType: Multilingual Entity Linking by Neural Type System Evolution (Technical Report)

DeepType explicitly integrates symbolic knowledge (parent-child relations from Wikidata/Wikipedia ontologies) into neural reasoning by reformulating type system design as a mixed-integer problem, selecting type axes via heuristic search (greedy, beam search) or stochastic optimization (cross-entropy method, genetic algorithms), guided by a Learnability heuristic (mean AUC) and an Oracle (upper bound on disambiguation accuracy), then fitting a Bi-LSTM type classifier with gradient descent. For entity linking on WikiDisamb30, CoNLL(YAGO), and TAC KBP 2010, the machine-discovered type system outperformed a human-designed 5-axis type system and existing methods—the genetic algorithm reached 94.879 on CoNLL(YAGO), and Oracle disambiguation accuracy reached 99.0% (CoNLL YAGO) and 98.6% (TAC KBP 2010) when types were predicted correctly. Type constraints reduced disambiguation complexity from O(N²) to O(N) and allowed adding new entities without retraining; cross-lingual tests showed similar Oracle accuracy on French, German, and Spanish, bilingual training was no worse than monolingual, and as NER pretraining it achieved F1 of 85.11 on OntoNotes 5.0 dev, beating the Chiu & Nichols baseline of the time.

## Practical use

Shows how to automatically design task-oriented type systems and embed symbolic constraints into neural outputs, with concrete reference value for entity linking system design, learnability heuristics, and combining symbolic and neural methods; the authors open-sourced code (github.com/openai/deeptype).

## Evidence and limitations

Results are based on February 2017 Wikipedia/Wikidata data and benchmarks, a historical evaluation not representing current system performance; Oracle accuracy is an upper bound assuming perfect type prediction, and high Oracle accuracy only indicates type prediction is the bottleneck, not that the task is solved. The NER transfer could not fully replace lexicon features, and the type system is optimized for disambiguation, making it task-specific.

[Source](https://arxiv.org/pdf/1802.01021)
