# DeepType: Multilingual Entity Linking by Neural Type System Evolution (Technical Report)

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/c9536189af978812d114f96921e2f4bc17829481aa8a89f07d45aebf99e0db5e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-02-03

DeepType explicitly integrates symbolic knowledge (parent-child relations from Wikidata/Wikipedia ontologies) into neural reasoning by reformulating type system design as a mixed-integer problem, selecting type axes via heuristic search (greedy, beam search) or stochastic optimization (cross-entropy method, genetic algorithms), guided by a Learnability heuristic (mean AUC) and an Oracle (upper bound on disambiguation accuracy), then fitting a Bi-LSTM type classifier with gradient descent. For entity linking on WikiDisamb30, CoNLL(YAGO), and TAC KBP 2010, the machine-discovered type system outperformed a human-designed 5-axis type system and existing methods—the genetic algorithm reached 94.879 on CoNLL(YAGO), and Oracle disambiguation accuracy reached 99.0% (CoNLL YAGO) and 98.6% (TAC KBP 2010) when types were predicted correctly. Type constraints reduced disambiguation complexity from O(N²) to O(N) and allowed adding new entities without retraining; cross-lingual tests showed similar Oracle accuracy on French, German, and Spanish, bilingual training was no worse than monolingual, and as NER pretraining it achieved F1 of 85.11 on OntoNotes 5.0 dev, beating the Chiu & Nichols baseline of the time.

## Practical use

Shows how to automatically design task-oriented type systems and embed symbolic constraints into neural outputs, with concrete reference value for entity linking system design, learnability heuristics, and combining symbolic and neural methods; the authors open-sourced code (github.com/openai/deeptype).

## Evidence and limitations

Results are based on February 2017 Wikipedia/Wikidata data and benchmarks, a historical evaluation not representing current system performance; Oracle accuracy is an upper bound assuming perfect type prediction, and high Oracle accuracy only indicates type prediction is the bottleneck, not that the task is solved. The NER transfer could not fully replace lexicon features, and the type system is optimized for disambiguation, making it task-specific.

[Source](https://arxiv.org/pdf/1802.01021)
