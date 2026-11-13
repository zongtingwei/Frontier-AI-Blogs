# Scaling Laws and Mechanistic Interpretability of Learning from Repeated Data

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/43358820e4c4d95f01571b912682a68ff01ea4d77889f9819fb6d21fbbf13ba9.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-05-21

The report combines scaling laws and mechanistic interpretability to study repeated data, mixing a randomly selected repeated subset with otherwise unrepeated text, varying model size, subset size, and the repeated-token fraction, and training decoder-only Transformers on a fixed 100-billion-token budget while evaluating held-out loss, passage copying, and prefix matching. Harm concentrated in particular repetition-frequency ranges, with repeated-subset training loss approaching zero while test loss showed double descent or long plateaus: an approximately 800-million-parameter model exposed about 100 times to a subset equivalent to 0.1% of the total training-token budget, making up 10% of training tokens, could perform nearly as poorly as a 340-million-parameter control, while just 3% repeated tokens at the worst frequency could reduce effective model size on copying tasks to about one-third. Prefix matching and small attention-model inspections linked declining copying ability to impaired induction-head metrics, similar effects appeared in Python training, and some fine-tuning experiments retained the harms of repeated pretraining, although the idea that memorization consumes capacity and crowds out generalization remains a hypothesis, and loss-based results do not establish equally large downstream-task declines.

## Practical use

The study can inform corpus deduplication, repeated-sampling ratios, and diagnosis of unusual learning curves. Monitoring repeated-subset loss, held-out loss, and copying ability together may reveal specific capability declines hidden by aggregate loss.

## Evidence and limitations

All models used a fixed training-token budget rather than compute-optimal configurations, and repetition of random subsets does not directly represent deliberate upweighting of high-quality data. Fits to the degradation region were noisy, conclusions about much larger models were extrapolations, downstream NLP tasks and systematic regularization studies were absent, and the specific causal mechanism behind induction-head impairment was not established.

[Source](https://arxiv.org/pdf/2205.10487)
