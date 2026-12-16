---
article_id: f5a9eab6deb7675c5a34
source_content_hash: a1c3ba73ed4f9365cecaa397eb849d316a72bb08ee82baf5a8af6cb665c5a64f
source_summary_hash: f16563882201ee8525ac254d96f9a141370b41837fd541d20cf12b3d680fb5e1
generated_at: '2026-12-16T04:24:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: models solve only 17.2% of tasks on average. Even the best-performing
  model, GPT-5.1, solves only 23.7%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:25:58+00:00'
  input_hash: 22599a2d5599bb0bdea141f77443be60bc0e6e5929a179571bfddf921c27911d
---

# CL-bench: A Benchmark for Context Learning

A joint technical report from Tencent Hunyuan and Fudan University introduces CL-bench, which evaluates language models' context learning—the ability to acquire knowledge beyond pretraining from complex task contexts and solve problems with it. Built by domain experts, the benchmark contains 500 complex contexts, 1,899 tasks, and 31,607 verification rubrics (averaging 16.6 rubrics per task); contexts average 10.4K tokens (max 65K) and span four major categories—domain knowledge reasoning, rule system application, procedural task execution, and empirical discovery and simulation—with 18 subcategories. To avoid pretraining contamination, contexts were constructed via fictional creation, modification of existing knowledge, and inclusion of obscure or emerging content; a no-context ablation drops GPT-5.1's solve rate to 0.9%, confirming task dependence on context. Evaluation uses GPT-5.1 as rubric verifier with strict all-pass scoring: across ten frontier models the average solve rate is only 17.2%, with the best model GPT-5.1 at 23.7%, and empirical discovery/simulation is hardest at 11.8% average. Error analysis finds the dominant failure modes are ignoring context (consistently above 55%) and misusing context (consistently above 60%), plus format errors above 30%; solve rates decline as context length grows, and long-context reasoning and instruction following are necessary but not sufficient.

## Practical use

The report quantifies the gap and failure modes of frontier models in learning new knowledge from context, and offers a reference pipeline and analysis framework for building contamination-resistant evaluation sets, rubric-driven automatic assessment, and context-learning-oriented training data and curricula.

## Evidence and limitations

Results rest on a self-built benchmark with GPT-5.1 as automated verifier; scores are averaged over three runs with standard deviations reported, but LLM scoring may introduce bias and no human baseline was established. Coverage is limited to text contexts and 18 subcategories, excluding multimodality and long-horizon interactive dynamics, and conclusions apply to this benchmark rather than general real-world deployment capability.

[Source](https://arxiv.org/pdf/2602.03587)
