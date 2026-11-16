---
article_id: 29578a85932db50f83bd
source_content_hash: 524abf1bab91a33b7572568bc1665d135d1f596460df93bb4b1c2ec0247055fc
generated_at: '2026-11-16T07:18:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 524abf1bab91a33b7572
source_anchor: the most capable model in the Qwen family to date
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:18:00+00:00'
  source_content_hash: 524abf1bab91a33b7572568bc1665d135d1f596460df93bb4b1c2ec0247055fc
  reading_scope: full_text
---

# Qwen3.8-Max 发布：编码与协作能力展示

博客介绍 Qwen 团队发布 Qwen3.8-Max，参数规模 2.4 万亿（激活 95B），基于 Qwen 3.5 架构，官方称其为 Qwen 家族中能力最强的模型，并计划一周后在 Hugging Face 和 ModelScope 开源权重。博客展示了三个自主编码案例：10 天以上自主构建自演化工程框架（截至 2026 年 7 月 30 日累计 265 commits、127 PRs、151 issues）；仅凭论文从零复现《Unified Data Selection for LLM Reasoning》实验并在 AIME24 上超过原方法 2.7 个百分点；24 小时内参加 Tianchi 多模态对话意图识别比赛，准确率从 0.60 升至 0.853，超过 526 支人类队伍中的 458 支。其他部分包括真实工作流强化学习系统、芯片设计（GCD/RSA 加速器从 8,298 门优化至 678 门）、365 天电商运营模拟（最终余额 ¥416,252，超越第二名 GLM 5.2 达 38%）以及多模态智能体基准结果。

**阅读价值：**了解该模型官方报告的编码、长时程任务、多模态智能体基准成绩（如 PaperBench 93.0、OSWorld-Verified 86.1），以及 API 接入方式：支持 reasoning_effort 三档设置，兼容 OpenAI/Anthropic 协议，可在 Claude Code、Codex、Qoder、Qwen Code 等工具中配置使用；文中附有完整配置代码示例。

**证据与限制：**所有成绩为厂商自报，部分基准使用内部自建基准（如 QwenSWEBench、RecreationBench、E-Commerce Bench），第三方评测中 Fable5 结果可能涉及回退；竞赛成绩、复现实验结果与工作流展示均为官方单次报告，无法独立核实，用户反馈部分为定性描述。

[原文](https://qwen.ai/blog?id=qwen3.8)
