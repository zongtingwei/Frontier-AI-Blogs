---
article_id: f14c51ae873c7721b098
source_content_hash: 0b093b7707cc84373cfc79527884caf6aa3f551079188499da3bf3e9036a7e7a
generated_at: '2026-11-13T07:47:56+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 650c41e2d875e5
source_anchor: It receives both the text and the image as a single stream of data
validation: schema, Chinese text, exact source anchor, source version
---

# DALL·E：从文本生成图像

文章介绍初代DALL·E：一个拥有120亿参数、用文本与图像配对数据训练的自回归Transformer，将文字和图像编码为同一序列。官方展示其概念组合、拟人化生成、视角与风格控制，以及特定区域补全等能力，并探索图像转换与视觉类比任务。交互展示采用CLIP对每个提示的512个样本排序后选取前32个。

**阅读价值：**帮助理解早期文本生成图像的统一序列建模路线，以及属性绑定、组合生成和候选重排序的作用。

**证据与限制：**多对象属性与空间关系控制不稳定，等义改写也可能失败；展示结果经过重排序，不能当作单次生成成功率，社会影响分析当时仍属计划。

[原文](https://openai.com/index/dall-e)
