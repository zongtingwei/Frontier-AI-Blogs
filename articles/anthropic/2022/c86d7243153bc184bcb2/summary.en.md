---
article_id: c86d7243153bc184bcb2
source_content_hash: dd49db27863480f1a9ca4a6202763252e074817602e1ac1d1bed221670e957fd
source_summary_hash: a70746406c24ce7bef3f6defe014917ce054251b8ff807b067494e39bb01c7ad
generated_at: '2026-11-13T15:45:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We find a strong double descent phenomenon, in which repeated data
  can lead test
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 86c7fd0ae785369475836d896d3c81de1ceaafc95d7ba34a9a950b3bcdcdb9d9
---

# Scaling Laws and Mechanistic Interpretability of Learning from Repeated Data

The report combines scaling laws and mechanistic interpretability to study repeated data, mixing a randomly selected repeated subset with otherwise unrepeated text, varying model size, subset size, and the repeated-token fraction, and training decoder-only Transformers on a fixed 100-billion-token budget while evaluating held-out loss, passage copying, and prefix matching. Harm concentrated in particular repetition-frequency ranges, with repeated-subset training loss approaching zero while test loss showed double descent or long plateaus: an approximately 800-million-parameter model exposed about 100 times to a subset equivalent to 0.1% of the total training-token budget, making up 10% of training tokens, could perform nearly as poorly as a 340-million-parameter control, while just 3% repeated tokens at the worst frequency could reduce effective model size on copying tasks to about one-third. Prefix matching and small attention-model inspections linked declining copying ability to impaired induction-head metrics, similar effects appeared in Python training, and some fine-tuning experiments retained the harms of repeated pretraining, although the idea that memorization consumes capacity and crowds out generalization remains a hypothesis, and loss-based results do not establish equally large downstream-task declines.

## Practical use

The study can inform corpus deduplication, repeated-sampling ratios, and diagnosis of unusual learning curves. Monitoring repeated-subset loss, held-out loss, and copying ability together may reveal specific capability declines hidden by aggregate loss.

## Evidence and limitations

All models used a fixed training-token budget rather than compute-optimal configurations, and repetition of random subsets does not directly represent deliberate upweighting of high-quality data. Fits to the degradation region were noisy, conclusions about much larger models were extrapolations, downstream NLP tasks and systematic regularization studies were absent, and the specific causal mechanism behind induction-head impairment was not established.

[Source](https://arxiv.org/pdf/2205.10487)
