---
article_id: 9756910ded9dd7ae5aa5
source_content_hash: f21e6a41cffcad5816f332e6709cf6a9af65bd385c225526677c8b5346d91352
generated_at: '2026-11-19T05:31:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f21e6a41cffcad5816f3
source_anchor: Both variants are available in three sizes (0.6B, 4B, and 8B parameters)
  and support up to 119 languages
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:31:40+00:00'
  source_content_hash: f21e6a41cffcad5816f332e6709cf6a9af65bd385c225526677c8b5346d91352
  reading_scope: full_text
---

# Qwen3Guard 技术报告：三档分类与流式实时内容安全审核模型

报告介绍 Qwen3Guard 系列多语言安全审核（guardrail）模型，包含两个变体：Generative Qwen3Guard 将安全分类重构为指令跟随任务，输出 Safe/Controversial/Unsafe 三级判定并给出危害类别；Stream Qwen3Guard 在 Qwen3 基座上增加 token 级分类头，可在流式生成过程中逐 token 实时监测。两者均提供 0.6B、4B、8B 三种规格，官方称支持 119 种语言和方言。训练使用超过 119 万条正负样本，通过关键词引导合成、正负配对样本、多模型投票自动标注（在人工验证集上 F1 超过 0.9）、跨分区投票构建 Controversial 标签及 Qwen3-32B 蒸馏去噪等流程。评测覆盖英文、中文及多语言基准（如 ToxicChat、WildGuardTest、PolST、RTP-LX、PolyGuard-Response），报告称 Qwen3Guard-Gen 在 14 个公开英文基准中 8 个取得最优 F1，0.6B 版本可匹敌 10 倍以上规模的现有 guard 模型；Stream 版相比 Gen 版平均仅下降约 2 个 F1 点，检测不安全内容的延迟测试中约 86% 命中人工标注的首个不安全句子。报告还展示两个应用：以 Qwen3Guard 作为奖励信号做 Safety RL，在 Qwen3-4B 上将 WildGuard 评测的安全率从约 60 提升至 97 以上并避免过度拒答；以及接入 CARE 框架做实时干预，非思考模式安全分从 47.5 升至 85.7。模型以 Apache 2.0 许可发布。

**阅读价值：**可用于了解流式安全审核模型的架构设计（token 级分类头、Controversial 标签构建、token 级标注的 rollout+LLM judge 方法），以及 Safety RL 奖励设计与安全-有用性权衡的实验设置；报告中的基准对比表可作为选择 guard 模型和构建评测的参考。

**证据与限制：**所有性能数据为报告作者自报的基准评测结果，非第三方复现；Controversial 标签构建依赖 Qwen 系列模型自身预测，可能继承其偏差；报告自述模型易受对抗性提示绕过，标注偏差可能导致对特定人群或语言的不当标记，Stream 版在分布外和低资源语言下误报/漏报率可能升高，且不包含地域法规或文化自适应机制；PolST 为内部数据集，外部不可复核；Safety RL 与 CARE 干预的结论仅基于 Qwen3-4B 和 WildJailbreak 等特定评测设置。

[原文](https://raw.githubusercontent.com/QwenLM/Qwen3Guard/main/Qwen3Guard_Technical_Report.pdf)
