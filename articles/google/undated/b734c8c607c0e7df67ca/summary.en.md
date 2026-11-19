---
article_id: b734c8c607c0e7df67ca
source_content_hash: 77327532d06af96e1c1514b5b58c8bcbdaf3b8d06cab3047940a8a432d3df8c3
source_summary_hash: ca42c42a556f29f2da1d2765db196b199ffed786ce447b02082f6ec51af35689
generated_at: '2026-11-19T05:33:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Facade: High-Precision Insider Threat Detection'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:19+00:00'
  input_hash: 9627f0d1029c3a42c66271a83132d6665aca478698a71c27b7dae552ea0373d5
---

# Facade: High-Precision Insider Threat Detection Using Deep Contextual Anomaly Detection

This technical report describes Facade, Google's insider threat system serving as a last line of defense since 2018. The system uses a multimodal model resembling a two-tower recommender, with a context tower and multiple action towers that featurize document access, SQL table access, and HTTP/RPC request logs, using cosine distance as an anomaly score. To address the lack of labeled attack data, it introduces a 'positive sampling' contrastive learning strategy—randomly mismatching actions and contexts across subjects to create synthetic positive samples—trained only on benign historical data and theoretically shown to be equivalent to learning lift. The system also includes co-occurring event filtering and cluster-aggregation-based per-subject multi-event scoring. Evaluation in Google's real environment (over 100,000 employees, roughly ten billion events per year) had 15 volunteers run simulated attacks over two weeks following four attack playbooks (media platform, hardware product, AI research, security research), producing about 980 attack-related events. Results: overall false positive rate below 0.01% (event-level as low as 0.0003%), the cluster aggregator detected 3–4 of the 15 attackers under a budget of 10 audits per day, the model showed no significant performance decline a year after training and tolerated some label noise and poisoning. Deployed since 2018, the report says it surfaced previously unknown reconnaissance activity early on.

## Practical use

It provides a reference design and training paradigm for large-scale enterprise insider threat detection: self-supervised training on benign logs via positive sampling, featurization of open resources based on access history, aggregation scoring with monotonicity-style properties, and event-vs-subject detection trade-offs at low false positive rates. Reference implementations of the model and featurization pipeline are open-sourced for building similar systems or baselines. The report also documents simulated-attack evaluation methodology (quiet periods, temporal/spatial split validation, noise and poisoning experiments) and quantified false positive budget analysis.

## Evidence and limitations

Evaluation relies on Google's internal environment and self-built simulated attacks; data is not public, there is no public benchmark comparison, and there is no direct comparison to prior work. The system is contextual detection and cannot identify access indistinguishable from an employee's normal work; HTTP/RPC detection underperforms documents and SQL due to a poorly designed historical key; featurization assumes subjects are human employees with colleagues, so it does not apply to non-human identities like service accounts or AI agents; the aggregator does not fully satisfy monotonicity and idempotency. The model has some exposure to adversarial context manipulation (e.g., scheduling anomalous meetings), and the false positive/recall trade-off depends on organizational budget and risk tolerance.

[Source](https://arxiv.org/pdf/2412.06700)
