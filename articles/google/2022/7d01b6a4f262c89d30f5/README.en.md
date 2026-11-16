# Improving alignment of dialogue agents via targeted human judgements (Sparrow technical report)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/e7df8fc1e41dfc3b47a781958fc53e6467f3b0ba3b0c10db5040f7924097709a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-09-20

The report introduces Sparrow, an information-seeking dialogue agent built on Dialogue-Prompted Chinchilla 70B and trained with RLHF to be more helpful, correct, and harmless. Two key designs: splitting dialogue requirements into 23 natural-language rules (e.g., no stereotypes, no financial advice) that raters evaluate item by item to train rule-conditioned reward models, and letting the model generate search queries and cite Google results as inline evidence. RL uses A2C with self-play, human and LM red-team data, jointly optimizing a preference reward model and rule reward model, plus reranking of 8 sampled responses at inference. With RL plus reranking@8, 78% of evidence on factual questions was judged supporting and reasonable; rule violations under human adversarial probing dropped to 8%, the model beat prompting baselines in three preference comparisons, and matched GopherCite on single-turn QA. The rule-conditioned classifier achieved AUC 0.85 vs 0.77 for a general safety classifier, but RL fine-tuning increased distributional bias (Winogender score rose from 0.06 to 0.10, and BBQ ambiguous-question bias rose in 10 of 11 categories).

## Practical use

Details a concrete multi-objective RLHF implementation: rule-conditioned reward models, dialogue self-play RL, inline evidence retrieval, and test-time reranking, plus data collection protocols for adversarial probing and preference evaluation. Its bias analysis distinguishing instance harms from distributional harms is directly useful for designing dialogue-agent safety evaluations.

## Evidence and limitations

Results are DeepMind's own human evaluations; the 23-rule set does not fully cover the harm space, and violations for some rules (stereotypes, medical/legal advice, micro-offenses, insults) did not significantly improve, attributed to search results supporting violating content, limited annotation data, and rater bias. Support ratings do not verify factual correctness, correctness evaluations were small and non-adversarial and annotated by the authors rather than an independent party; scalability of the rule-conditioned reward model and low inter-annotator agreement on some rules (Krippendorff's alpha) remain open; the model is a 2022 research prototype, not deployed as a product.

[Source](https://arxiv.org/pdf/2209.14375)
