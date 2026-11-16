---
article_id: 29e5c54564200d5a1b93
source_content_hash: 1087e26abfc7482cc2ee63903466dfbe1a7b7fae9f31346d7be8118ce9a18d42
source_summary_hash: 9ada088d6b19e6b1ed6cc4116e1eaa02558d2e5da70c16472e1fd29700d319b8
generated_at: '2026-11-16T11:12:36+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Finally, we used this new dataset to fine tune
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:36+00:00'
  input_hash: c93f8580e719ff7e841e0e299d04b26da3f6db02c89d1f06982d4674e55fe276
---

# AligNet Brings Visual Model Representations Closer to Human Conceptual Structure

The researchers first froze SigLIP-SO400M and trained a small regularized adapter on THINGS human odd-one-out judgments to create a teacher. The teacher then generated AligNet using one million images, enabling full fine-tuning of student models without the overfitting and forgetting caused by direct tuning on the small human dataset. The team reports closer agreement with human judgments on multi-arrangement, the new Levels dataset, and other tasks, better few-shot learning and distribution-shift performance, and decision uncertainty correlated with human response times.

## Practical use

The method shows how synthetic human-like judgments can scale small cognitive-science datasets and reorganize visual representations, supporting research on conceptual hierarchies, generalization, and human-model disagreement.

## Evidence and limitations

The findings apply to the stated models, datasets, and tasks and do not establish that all vision systems will become more human-like or reliably perform in real-world settings. Teacher-generated data may inherit teacher biases, and the blog body does not quantify the individual improvements.

[Source](https://deepmind.google/blog/teaching-ai-to-see-the-world-more-like-we-do)
