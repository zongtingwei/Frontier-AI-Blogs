---
article_id: 3b62da45e2dc94f7a646
source_content_hash: 9a0a20dad0169a191f139f4e19643ee90c384ac92a39beac451cbefcf5f6e9a1
source_summary_hash: 66b6251f9c44b7a706c1f28e90743c1aaa870377aa3b095ccc4244086a838f8f
generated_at: '2026-12-16T12:54:10+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Trained with 12T tokens, Seed-OSS-36B has achieved impressive results
  on mainstream benchmarks
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:10+00:00'
  input_hash: 69845d70c255581642e680ee9074673720a280165dee224e3202d10d736b378a
---

# Seed-OSS-36B Open-Sourced with Long Context and Adjustable Thinking Budgets

Released under Apache-2.0, Seed-OSS-36B was trained on 12T tokens, natively supports contexts up to 512K, targets reasoning, agentic, and general tasks, and lets users adjust reasoning length. The Base version uses synthetic instruction data in pretraining, while Base-woSyn omits it. The official blog says synthetic data improves most benchmarks and that Instruct approaches or reaches the best results among similarly sized open-source models in mathematics, code, reasoning, agentic tasks, and long-text processing.

## Practical use

The paired base models support research into how synthetic instruction data in pretraining affects post-training. Adjustable thinking budgets and native long context can help manage inference costs and support experiments on tool use, issue resolution, and long documents.

## Evidence and limitations

The capability claims are official release-time evaluations. Scores appear in images, and the text does not list benchmark values, comparison models, or testing costs. Claims of practical low cost and best-in-class performance among similarly sized models cannot be generalized to every hardware setup, task, or later model.

[Source](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release)
