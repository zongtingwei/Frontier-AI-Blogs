# CL-bench: A Benchmark for Context Learning

[Tencent Hunyuan reports](../../../../indexes/en/tencent/reports.md) · [Archived PDF](files/467e03c67c97e1f8ba7a330d5ff0f90d1a8ad63a51f03e65a051cb36bf020881.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-02-03

A joint technical report from Tencent Hunyuan and Fudan University introduces CL-bench, which evaluates language models' context learning—the ability to acquire knowledge beyond pretraining from complex task contexts and solve problems with it. Built by domain experts, the benchmark contains 500 complex contexts, 1,899 tasks, and 31,607 verification rubrics (averaging 16.6 rubrics per task); contexts average 10.4K tokens (max 65K) and span four major categories—domain knowledge reasoning, rule system application, procedural task execution, and empirical discovery and simulation—with 18 subcategories. To avoid pretraining contamination, contexts were constructed via fictional creation, modification of existing knowledge, and inclusion of obscure or emerging content; a no-context ablation drops GPT-5.1's solve rate to 0.9%, confirming task dependence on context. Evaluation uses GPT-5.1 as rubric verifier with strict all-pass scoring: across ten frontier models the average solve rate is only 17.2%, with the best model GPT-5.1 at 23.7%, and empirical discovery/simulation is hardest at 11.8% average. Error analysis finds the dominant failure modes are ignoring context (consistently above 55%) and misusing context (consistently above 60%), plus format errors above 30%; solve rates decline as context length grows, and long-context reasoning and instruction following are necessary but not sufficient.

## Practical use

The report quantifies the gap and failure modes of frontier models in learning new knowledge from context, and offers a reference pipeline and analysis framework for building contamination-resistant evaluation sets, rubric-driven automatic assessment, and context-learning-oriented training data and curricula.

## Evidence and limitations

Results rest on a self-built benchmark with GPT-5.1 as automated verifier; scores are averaged over three runs with standard deviations reported, but LLM scoring may introduce bias and no human baseline was established. Coverage is limited to text contexts and 18 subcategories, excluding multimodality and long-horizon interactive dynamics, and conclusions apply to this benchmark rather than general real-world deployment capability.

[Source](https://arxiv.org/pdf/2602.03587)
