---
article_id: 1c2f4e3b793a65d05a04
source_content_hash: fe916dc4018a7e1537f05ce68938c5630a598b6d2431154b39da0615d197fbd5
generated_at: '2026-11-16T08:43:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fe916dc4018a7e1537f0
source_anchor: a 35-hour, fully autonomous kernel optimization run comprising over
  1,000 tool calls
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:09+00:00'
  source_content_hash: fe916dc4018a7e1537f05ce68938c5630a598b6d2431154b39da0615d197fbd5
  reading_scope: full_text
---

# Qwen3.7-Max 发布：面向智能体场景的旗舰模型

博客介绍 Qwen3.7-Max，定位为编码、办公自动化与长程自主执行的智能体基座模型，可通过 Alibaba Cloud Model Studio API 调用。官方报告的评测显示其在 SWE-Pro（60.6）、MCP-Mark（60.8）、GPQA Diamond（92.4）等基准上与多款同类模型对比具有竞争力。文中展示一项约35小时、1,158次工具调用的自主内核优化任务，在训练时未见过的 T-Head PPU 硬件上对 SGLang Extend Attention 内核实现10.0倍几何平均加速；另提及 YC-Bench 模拟任务中报告2.08M 美元营收及 RL 训练中自我演化出13条反 reward hacking 规则。

**阅读价值：**了解 Qwen3.7-Max 的智能体能力定位、官方基准数据与获取方式；博客给出 Claude Code、OpenClaw、Qwen Code 的接入配置示例，并建议智能体任务使用 preserve_thinking 特性；35小时内核优化案例详细拆解了五阶段优化路径，可作为长程自主智能体行为的参考。

**证据与限制：**所有性能数据为厂商自报评测结果，部分基准（如 QwenWebDev、CoWorkBench、QwenWorldBench）为内部基准；Kernel Bench L3 与内核优化结果基于特定测试条件（如 H100、限500次工具调用），不能直接推广到其他硬件或场景；营收模拟与 RL 监控结果仅来自官方描述，缺乏独立验证；跨框架泛化结论基于其自设评测。

[原文](https://qwen.ai/blog?id=qwen3.7)
