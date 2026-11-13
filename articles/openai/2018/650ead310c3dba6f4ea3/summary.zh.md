---
article_id: 650ead310c3dba6f4ea3
source_content_hash: 9906f69c688cfeff48caa746f781267424b2297a9836593a63d65c557f22c791
generated_at: '2026-11-13T07:50:17+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1442c1ffb9df3f
source_anchor: We’ve tried the method on five toy algorithmic tasks.
validation: schema, Chinese text, exact source anchor, source version
---

# 通过迭代放大学习复杂目标

文章提出迭代放大：在无法直接评价复杂任务时，借助任务分解与较小任务的解，逐层构建训练信号，再训练系统直接解决更大任务。其设想要求人类能拆解任务并完成最小子任务，但当时实验实际采用算法化监督，在五种玩具算法任务上取得与直接监督学习相近的表现，尚未引入真实人类反馈。

**阅读价值：**为研究难以直接标注或评价的目标提供监督构造思路，可用于分析任务分解、子解组合与逐层学习之间的关系。

**证据与限制：**证据仅限五种简单算法任务，尚未验证真实人类参与或超出人类能力的复杂任务；可扩展对齐能力属于研究设想，依赖可分解性等假设。

[原文](https://openai.com/index/learning-complex-goals-with-iterated-amplification)
