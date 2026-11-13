---
article_id: 7ff7a8c4064ad617246c
source_content_hash: 8bcda86f414b7fac44d8f38397ecc80ab990647632e9ff2684e0084830efbbe9
source_summary_hash: c50566ad598487e0e8bbbb6474fe5fe919067949d1fdafa3cbf6114e48948ead
generated_at: '2026-11-13T10:47:01+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The student learns to predict an output chosen by noisy voting among
  all of the teachers
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: e2b9495ea6538e14e7c32f6ff02920184bc346bdfe9a69bb9bac3fe91d50cf06
---

# Semi-supervised knowledge transfer for deep learning from private training data

The article introduces PATE (Private Aggregation of Teacher Ensembles): multiple teacher models are trained on disjoint sensitive data, and noisy voting among teachers guides a student model, with the teachers never published. The student cannot access individual teachers or the underlying data, and its privacy can be formalized with differential privacy even against attackers who inspect the student's internals. The authors report that, combined with improved privacy analysis and semi-supervised learning, the method achieved leading privacy-utility trade-offs on MNIST and SVHN at the time.

## Practical use

Offers a research approach for sensitive-data settings that transfers knowledge from teacher ensembles to a publishable model, and shows the privacy guarantee holds even when the model's internals are visible.

## Evidence and limitations

Only the abstract is provided; no specific privacy budgets, noise settings, or experimental numbers. Results are limited to the stated image datasets, and medical records serve only as motivation, not clinical validation.

[Source](https://openai.com/index/semi-supervised-knowledge-transfer-for-deep-learning-from-private-training-data)
