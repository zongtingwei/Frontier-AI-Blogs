---
article_id: 429b485cb82e3bfdc250
source_content_hash: b6b54472a8197e04a95a64b80f672d691892ba9cffe3533a1b69cdc218b94720
source_summary_hash: 15fd9165f86cd5e3990990d8694d30a19acda4f6c43acd9e7e5d45494608cccd
generated_at: '2026-11-13T15:31:47+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: can weak model supervision elicit the full capabilities of a much stronger
  model
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 214af6584743e151808c10be32f19df36c6a5a634865d4082fc73e9570ce3514
---

# Weak-to-Strong Generalization: Can Weak Supervision Elicit Strong Model Capabilities?

The report studies whether weak supervision can elicit the capabilities of a much stronger model as an analogy for aligning superhuman models: small models trained on ground-truth labels supply soft prediction labels for larger pretrained GPT-4-family models spanning roughly seven orders of magnitude of pretraining compute, while strong models fine-tuned on ground-truth labels define a performance ceiling measured against using performance gap recovered (PGR), across 22 NLP classification datasets, lichess chess puzzles, and an internal ChatGPT reward-modeling dataset. With naive weak-label fine-tuning, strong students almost always outperform weak supervisors and typically recover about half the NLP performance gap even with very weak supervisors, but remain well below the strong-model ceiling, particularly in reward modeling, where PGR is usually only about 10%, suggesting that naive RLHF may not scale directly to superhuman models. Simple interventions improve results: an auxiliary confidence loss raises median NLP PGR from about 25% to nearly 80% for the smallest supervisor and largest student, bootstrapping through intermediate models helps on chess, and unsupervised generative fine-tuning improves reward-modeling PGR by about 10–20%, reaching about 30–40% when combined with ground-truth early stopping; the report also examines students overfitting weak-label errors within less than one epoch, how student–supervisor agreement relates to scale, and how weak-label error structure affects generalization.

## Practical use

Alignment and scalable-supervision researchers can reuse the weak-supervisor, strong-student, and strong-ceiling comparison framework, the PGR metric, and the open-source code at github.com/openai/weak-to-strong. The report also offers transferable ideas involving auxiliary confidence losses, bootstrapping, and generative fine-tuning, alongside analysis of weak-label overfitting and error structure.

## Evidence and limitations

The authors describe these methods as proofs of concept rather than deployable solutions, with assumptions that may not hold for future superhuman models: pretraining leakage may mean NLP task capabilities were already implicitly observed, and future models may more readily imitate human supervisors' errors—in appendix experiments, making weak labels directly imitable in context reduces baseline PGR to about zero. Some improvements rely on ground-truth early stopping described as "cheating," reward-modeling recovery remains low, and findings from the OpenAI internal data and GPT-4-family models used at the time are not guaranteed to transfer to other models or future paradigms.

[Source](https://cdn.openai.com/papers/weak-to-strong-generalization.pdf)
