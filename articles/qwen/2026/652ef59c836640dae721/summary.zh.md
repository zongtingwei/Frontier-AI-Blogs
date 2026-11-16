---
article_id: 652ef59c836640dae721
source_content_hash: 84082863e7f3cbf11e6d379db0d15e0f3a2df6c62b0affaf2067fd218475e969
generated_at: '2026-11-16T08:43:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 84082863e7f3cbf11e6d
source_anchor: achieves over 70% on SWE-Bench Verified using the SWE-Agent scaffold
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:26+00:00'
  source_content_hash: 84082863e7f3cbf11e6d379db0d15e0f3a2df6c62b0affaf2067fd218475e969
  reading_scope: full_text
---

# Qwen3-Coder-Next：面向编程 Agent 的小型混合架构开源模型

博客介绍 Qwen3-Coder-Next，一个基于 Qwen3-Next-80B-A3B-Base（混合注意力加 MoE 架构，3B 激活参数）的开源权重编程模型，专用于编程 Agent 和本地开发。训练路线是扩大 Agent 化训练信号：在可验证编程任务和可执行环境中做持续预训练、高质量轨迹监督微调、领域专家训练与蒸馏，强调长程推理、工具使用和执行失败恢复。官方报告称该模型在 SWE-Agent 脚手架下 SWE-Bench Verified 得分超过 70%，并在 SWE-Bench Pro 上通过增加 Agent 轮数提升成绩，效率上与激活参数多 10 至 20 倍的模型表现相当。

**阅读价值：**可用于评估小激活参数 MoE 模型在本地部署编程 Agent 场景的可行性与成本收益权衡；其 Agent 化训练配方（可执行环境反馈、专家蒸馏）可作为训练编程 Agent 的方法参考；文中的 SWE-Bench、TerminalBench 2.0、Aider 等评测结果可用于横向对比。

**证据与限制：**主要数据来自厂商自报基准测试和官方报告，具体测试配置、脚手架版本与基线模型对比条件需查技术报告核实；'与更大模型表现相当'基于特定基准，不代表所有任务泛化；官方自己也指出模型仍有改进空间。

[原文](https://qwen.ai/blog?id=qwen3-coder-next)
