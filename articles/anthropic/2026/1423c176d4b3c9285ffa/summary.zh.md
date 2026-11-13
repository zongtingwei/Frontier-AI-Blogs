---
article_id: 1423c176d4b3c9285ffa
source_content_hash: 38f5d06f6ae4a4d72184c92a024557d4742758040aaa76d446f848c61d432f75
generated_at: '2026-11-13T07:06:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b1ac540a7f0c8d
source_anchor: the gap between the most- and least-resourced setups on Terminal-Bench
  2.0 was 6 percentage points
validation: schema, Chinese text, exact source anchor, source version
---

# 量化智能体编程评测中的基础设施噪声

Anthropic 在固定模型、任务集与评测框架后调整资源配置，发现 Terminal-Bench 2.0 从严格限制到不设上限时，成功率相差 6 个百分点。资源余量约增至三倍前，主要减少基础设施错误，成绩变化仍在噪声范围；继续放宽则支持更耗资源的解题策略，SWE-bench 实验也出现较小提升。文章建议分别报告资源保障量和硬上限，并用实验校准两者之间的范围。

**阅读价值：**为复现排行榜、设计容器资源限制和比较模型提供直接方法，提醒评测者将运行环境作为实验变量控制。

**证据与限制：**三倍余量是特定实验中的经验结果，不能作为所有评测的固定标准；非 Claude 模型尚未严格验证，时段与 API 延迟影响也仅为观察性描述。

[原文](https://www.anthropic.com/research/infrastructure-noise)
