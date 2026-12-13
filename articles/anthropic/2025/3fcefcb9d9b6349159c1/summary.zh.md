---
article_id: 3fcefcb9d9b6349159c1
source_content_hash: 8a298d1ad34a248772d6e4130f77c86198e9c2af87a55a2686b30903115502f9
generated_at: '2026-12-13T12:36:30+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8a298d1ad34a248772d6
source_anchor: Bloom generates targeted evaluation suites for arbitrary behavioral
  traits
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:30+00:00'
  source_content_hash: 8a298d1ad34a248772d6e4130f77c86198e9c2af87a55a2686b30903115502f9
  reading_scope: full_text
---

# Bloom：开源自动化行为评估工具介绍

博客介绍 Anthropic 发布的开源工具 Bloom，可根据单一行为描述自动生成有针对性的评估套件，通过理解、构思、rollout 和判断四个阶段量化行为出现频率。官方报告称用 Bloom 在几天内为妄想性谄媚、指令性长期破坏、自我保存和自我偏好四种行为生成了 16 个前沿模型的基准结果。验证方面，Bloom 在十种人工设计的怪癖行为中九种成功区分模型与基线；人工标注 40 份转录的对比中，Claude Opus 4.1 作为评判模型与人类评分的 Spearman 相关性最高（0.86）。

**阅读价值：**可用于快速为任意行为特质生成可复现的评估流水线，无需自行搭建评估工程；种子文件配置、Inspect 兼容导出和 Weights & Biases 集成便于大规模实验与结果引用。

**证据与限制：**评估指标基于评判模型打分，与人类判断的相关性依赖所选评判模型（研究时 Opus 4.1 最高）；绝对分数随配置变化，仅模型排名相对稳定；基准结果为厂商自报，且各模型 elicitation rate 数值应结合对应种子文件解读。

[原文](https://www.anthropic.com/research/bloom)
