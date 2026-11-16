---
article_id: 3dc327a2f01772d1795c
source_content_hash: e3553756a34c60716660473afd297ea6cd04b63764f8e0cc1c04ad00c769b259
generated_at: '2026-11-16T07:18:06+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: e3553756a34c60716660
source_anchor: Gains held steady across different context lengths and concurrency
  levels, showing it can locate bottlenecks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:18:06+00:00'
  source_content_hash: e3553756a34c60716660473afd297ea6cd04b63764f8e0cc1c04ad00c769b259
  reading_scope: full_text
---

# Hy4 preview：面向软件工程、办公与科研的模型预览版

博客介绍 Hy4 preview：总参数7700亿、激活参数490亿，上下文窗口100万 token，通过扩大预训练与后训练，并引入腾讯内部专家的工作任务数据，提升软件工程、办公分析、游戏开发和科研能力。官方报告其将推理系统吞吐量提高31.8%，并与 Hyra 协作使指定分子动力学模拟提速至原来的2倍。163名内部专家对203项工程任务的盲评中，其平均评分略高于 GLM 5.3 和 Kimi K3。

**阅读价值：**可参考其并行协调 Codex 实验、定位推理瓶颈及优化分子动力学计算的案例，设计研发代理的任务流程与评估指标；办公案例也提供了多文件核对和来源追溯的任务样例。

**证据与限制：**结果均为官方报告，盲评参与者来自内部，所给文本未包含图中完整基准数据。分子动力学与量子输运案例属于计算优化或模拟验证，不代表湿实验或临床结果；数学证明链接的内容未提供，不能据此独立核验。博客亦承认该早期版本存在推理耗时偏长和过度自检问题。

[原文](https://hunyuan.tencent.com/hy4-preview)
