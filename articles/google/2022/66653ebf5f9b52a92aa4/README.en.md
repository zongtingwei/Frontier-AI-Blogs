# Sparrow Technical Report: Aligning an Information-Seeking Dialogue Agent via Rule-Based Human Feedback and Evidence Retrieval

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/9ae6a6dc290da219790d5cb1cd4778773ec45a28b50a91a96c9abb37904d4a28.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-09-20

Sparrow is an information-seeking dialogue agent based on Chinchilla 70B, trained with RLHF to be more helpful, correct, and harmless. It introduces two additions: breaking dialogue requirements into 23 natural-language rules (e.g., no financial advice, no claiming a physical body) that raters judge individually to train a rule-conditioned reward model, optimized jointly with a preference reward via A2C reinforcement learning; and, following GopherCite, generating search queries and citing Google search snippets as inline evidence. Key results: for factual questions, 78% of answers with evidence were judged supported by evidence and reasonable; rule violations dropped to 8% under adversarial human probing, with higher preference rates than prompting baselines; the rule-conditioned classifier outperformed a general safety classifier on AUC (0.85 vs 0.77) with less data. The report also found RL tuning amplifies dataset bias: BBQ ambiguous-case bias scores rose from about 0.05 to 0.10, the model answers 'I don't know' less often, and improvements on rules about stereotypes and medical/legal advice were limited.

## Practical use

Offers a view of the full engineering pipeline of an early RLHF dialogue agent: rule-based adversarial probing, multi-objective reward modeling, self-play RL, reranking@8, and memory-efficient multi-model training with shared frozen layers. Its findings that rule-conditioned reward models beat general safety classifiers, and that instance-level harm mitigation can worsen distributional bias, are directly useful for safety alignment research design.

## Evidence and limitations

The rule set is only 23 items and the report explicitly states it is not comprehensive and must be expanded before real deployment; evidence uses a single ~500-character search snippet per turn with no multi-step retrieval. The 78% support rate and 8% violation rate come from self-built rater evaluations, small-scale correctness assessment was labeled by the paper's authors, distributional bias analysis is limited to benchmarks like Winogender, Winobias, and BBQ, and the data reflect 2022, making this a historical research report.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Authors-Notes/sparrow/sparrow-final.pdf)
