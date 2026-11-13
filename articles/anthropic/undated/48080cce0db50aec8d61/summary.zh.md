---
article_id: 48080cce0db50aec8d61
source_content_hash: 5b3e3833a737c8dd54207760eb84ecd2528210a6a8f2e0623c137d5a6e7267e0
generated_at: '2026-11-13T15:10:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5b3e3833a737c8dd5420
source_anchor: Claude 2 was developed by Anthropic and released in July 2023.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:10:32+00:00'
  source_content_hash: 5b3e3833a737c8dd54207760eb84ecd2528210a6a8f2e0623c137d5a6e7267e0
---

# Claude 2 模型卡：安全性、对齐与能力评测报告

报告介绍 Claude 2（Anthropic 于2023年7月发布）：基于 transformer 架构，经无监督学习、RLHF 和 Constitutional AI（含监督与 RL 阶段）训练，训练数据截止2023年初，约10%为非英语。对齐评测方面，人类偏好 Elo 显示 Claude 2 在 helpfulness 和 honesty 上优于 Claude 1.3，harmlessness 相近；BBQ 偏见评测显示偏见低于 Claude 1；TruthfulQA 与 438 题的 HHH 评测均显示改进；在328个含越狱的保留提示上，仅1例约半数采样被判为有害。能力评测：200K token 上下文（发布时支持100K）、Flores 200 上43种语言翻译、Codex HumanEval 71.2%、GSM8k 88.0%、MMLU 78.5%；标准化测试包括 GRE（ verbal 165 约95百分位、quantitative 154 约42百分位）、MBE 76.5%、USMLE 三步分别 68.9%/63.3%/67.2%。与 Alignment Research Center (ARC) 合作的安全审计未发现自主复制等危险能力。报告承认模型仍会编造事实、存在偏见且可被越狱。

**阅读价值：**可用于了解 Claude 2 当时的能力边界与评测方法：各基准的具体分数与 shot 设置、翻译能力按语言的粗略分布、对齐与红队评测流程，以及判断该模型是否适合编码、长文档处理（可生成约4000 token 连贯输出）、结构化数据（JSON/XML/YAML）转换等场景的依据。

**证据与限制：**评测为 Anthropic 自报结果，人类反馈评测依赖众包场景，报告自述其不能完全代表真实使用；USMLE 测试去除了图像题并转录表格，MBE、GRE 为官方练习题而非正式考试成绩；有害性判断部分依赖自动化偏好模型；BLEU 分数仅是翻译质量的粗略指标；标准化测试结果不构成专业能力或临床、法律能力的证明；训练数据细节为专有信息，未完整公开。

[原文](https://www-cdn.anthropic.com/bd2a28d2535bfb0494cc8e2a3bf135d2e7523226/Model-Card-Claude-2.pdf)
