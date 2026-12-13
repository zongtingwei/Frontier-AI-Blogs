---
article_id: 1423c176d4b3c9285ffa
source_content_hash: dfd9b5f0f825c4473ef23917a8f0de8e9826a30383fc5bd968d622f8552a097a
generated_at: '2026-12-13T12:36:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: dfd9b5f0f825c4473ef2
source_anchor: the gap between the most- and least-resourced setups on Terminal-Bench
  2.0 was 6 percentage points
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:12+00:00'
  source_content_hash: dfd9b5f0f825c4473ef23917a8f0de8e9826a30383fc5bd968d622f8552a097a
  reading_scope: full_text
---

# Agentic 编程评测中的基础设施噪声量化：资源配置如何影响 Terminal-Bench 分数

博客介绍 Anthropic 在 Terminal-Bench 2.0 上用同一 Claude 模型、同一 harness 测试六种资源配置（从严格按任务规格执行到完全不设上限），发现成功率随资源余量上升：从 1x 严格执行到不设上限总分提升 6 个百分点（p<0.01），基础设施错误率从 5.8% 降至 0.5%。约 3x 以内额外资源主要消除 OOM 等基础设施错误，3x 以上则开始真正帮助 agent 解决原本无法完成的任务，改变评测实际测量的内容。SWE-bench 交叉实验中效应方向一致但幅度较小（5x 时仅高 1.54 个百分点）。

**阅读价值：**帮助评测开发者和使用榜单结果的人理解：容器资源配置与执行方式是被忽视的实验变量，2-3 个百分点以内的榜单差距可能来自基础设施而非模型能力。博客建议按任务分别指定资源保证值和硬上限，并用实证校准使上下限分数差异落在噪声范围内。

**证据与限制：**实验主要基于 Anthropic 自有模型和其在 Google Kubernetes Engine 上的集群，对非 Claude 模型仅有初步观察未经严格测试；时间与时段对通过率的影响仅是轶事性观察未量化；建议系数（如 3x）随基准与任务分布而变，只具参考价值。

[原文](https://www.anthropic.com/research/infrastructure-noise)
