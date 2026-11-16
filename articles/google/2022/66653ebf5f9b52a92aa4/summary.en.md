---
article_id: 66653ebf5f9b52a92aa4
source_content_hash: 2cb93c920033688a89cd44ce814bf61cf867e1f26e8c71fe5abfcb6c13be97bd
source_summary_hash: 66443d471203dfb6c3a0cc3c7361837354e20d12999832cb2191e6d44f462a62
generated_at: '2026-11-16T15:50:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: violating our rules only 8% of the time when probed
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: 94fb6208fca20ca9432eaf316deb6b0ff37ef193154a7ef219344a1c8a232475
---

# Sparrow Technical Report: Aligning an Information-Seeking Dialogue Agent via Rule-Based Human Feedback and Evidence Retrieval

Sparrow is an information-seeking dialogue agent based on Chinchilla 70B, trained with RLHF to be more helpful, correct, and harmless. It introduces two additions: breaking dialogue requirements into 23 natural-language rules (e.g., no financial advice, no claiming a physical body) that raters judge individually to train a rule-conditioned reward model, optimized jointly with a preference reward via A2C reinforcement learning; and, following GopherCite, generating search queries and citing Google search snippets as inline evidence. Key results: for factual questions, 78% of answers with evidence were judged supported by evidence and reasonable; rule violations dropped to 8% under adversarial human probing, with higher preference rates than prompting baselines; the rule-conditioned classifier outperformed a general safety classifier on AUC (0.85 vs 0.77) with less data. The report also found RL tuning amplifies dataset bias: BBQ ambiguous-case bias scores rose from about 0.05 to 0.10, the model answers 'I don't know' less often, and improvements on rules about stereotypes and medical/legal advice were limited.

## Practical use

Offers a view of the full engineering pipeline of an early RLHF dialogue agent: rule-based adversarial probing, multi-objective reward modeling, self-play RL, reranking@8, and memory-efficient multi-model training with shared frozen layers. Its findings that rule-conditioned reward models beat general safety classifiers, and that instance-level harm mitigation can worsen distributional bias, are directly useful for safety alignment research design.

## Evidence and limitations

The rule set is only 23 items and the report explicitly states it is not comprehensive and must be expanded before real deployment; evidence uses a single ~500-character search snippet per turn with no multi-step retrieval. The 78% support rate and 8% violation rate come from self-built rater evaluations, small-scale correctness assessment was labeled by the paper's authors, distributional bias analysis is limited to benchmarks like Winogender, Winobias, and BBQ, and the data reflect 2022, making this a historical research report.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Authors-Notes/sparrow/sparrow-final.pdf)
