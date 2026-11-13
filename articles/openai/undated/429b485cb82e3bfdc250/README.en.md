# Weak-to-Strong Generalization: Can Weak Supervision Elicit Strong Model Capabilities?

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/1f655c3d9a5cfaab535e2c0b1901b56dd9260c15a79ac6b237ef548c03041098.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report studies whether weak supervision can elicit the capabilities of a much stronger model as an analogy for aligning superhuman models: small models trained on ground-truth labels supply soft prediction labels for larger pretrained GPT-4-family models spanning roughly seven orders of magnitude of pretraining compute, while strong models fine-tuned on ground-truth labels define a performance ceiling measured against using performance gap recovered (PGR), across 22 NLP classification datasets, lichess chess puzzles, and an internal ChatGPT reward-modeling dataset. With naive weak-label fine-tuning, strong students almost always outperform weak supervisors and typically recover about half the NLP performance gap even with very weak supervisors, but remain well below the strong-model ceiling, particularly in reward modeling, where PGR is usually only about 10%, suggesting that naive RLHF may not scale directly to superhuman models. Simple interventions improve results: an auxiliary confidence loss raises median NLP PGR from about 25% to nearly 80% for the smallest supervisor and largest student, bootstrapping through intermediate models helps on chess, and unsupervised generative fine-tuning improves reward-modeling PGR by about 10–20%, reaching about 30–40% when combined with ground-truth early stopping; the report also examines students overfitting weak-label errors within less than one epoch, how student–supervisor agreement relates to scale, and how weak-label error structure affects generalization.

## Practical use

Alignment and scalable-supervision researchers can reuse the weak-supervisor, strong-student, and strong-ceiling comparison framework, the PGR metric, and the open-source code at github.com/openai/weak-to-strong. The report also offers transferable ideas involving auxiliary confidence losses, bootstrapping, and generative fine-tuning, alongside analysis of weak-label overfitting and error structure.

## Evidence and limitations

The authors describe these methods as proofs of concept rather than deployable solutions, with assumptions that may not hold for future superhuman models: pretraining leakage may mean NLP task capabilities were already implicitly observed, and future models may more readily imitate human supervisors' errors—in appendix experiments, making weak labels directly imitable in context reduces baseline PGR to about zero. Some improvements rely on ground-truth early stopping described as "cheating," reward-modeling recovery remains low, and findings from the OpenAI internal data and GPT-4-family models used at the time are not guaranteed to transfer to other models or future paradigms.

[Source](https://cdn.openai.com/papers/weak-to-strong-generalization.pdf)
