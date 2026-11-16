---
article_id: 3b62da45e2dc94f7a646
source_content_hash: fc0f5f2d831226bf0668c70dd321389d0b2dd33a370c6260848738d740a852b1
generated_at: '2026-11-16T08:43:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fc0f5f2d831226bf0668
source_anchor: designed for powerful long-context, reasoning, agent and general capabilities
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:50+00:00'
  source_content_hash: fc0f5f2d831226bf0668c70dd321389d0b2dd33a370c6260848738d740a852b1
  reading_scope: full_text
---

# Seed-OSS-36B 开源模型发布

博客介绍字节跳动 Seed 团队以 Apache-2.0 许可开源 Seed-OSS-36B 模型，使用 12T tokens 训练。模型原生支持最长 512K 上下文，提供可动态调节的思考预算以控制推理长度，并针对推理与工具使用、问题解决等 agent 任务做了优化。官方还同时发布含与不含合成指令数据的两个 Base 版本，以及后训练得到的 Instruct 版本，官方评测称其在同规模开源模型中数学、代码、推理与长文本处理接近或达到最好水平。

**阅读价值：**开发者可了解该开源 36B 模型的上下文长度、思考预算控制等特性，用于选型对比、本地部署实验或后训练研究；两个 Base 版本为研究合成指令数据对预训练影响提供了对照材料。

**证据与限制：**评测结果为官方自报的基准测试成绩，未包含第三方独立验证；发布时间标注为 2025-08-21，后续迭代情况以官方更新为准。

[原文](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release)
