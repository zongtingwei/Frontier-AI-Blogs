---
article_id: e943411c2e8b32ee0aed
source_content_hash: a402667affb07e9886e06e60ee9ff81e37184bb5e30f6ac2c9fdb7ae11cd639e
generated_at: '2026-11-13T07:12:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: f34ede57dc4465
source_anchor: trained to reason from a provided policy in order to label content
  under that policy.
validation: schema, Chinese text, exact source anchor, source version
---

# gpt-oss-safeguard 技术报告简介

文章介绍由 gpt-oss 后训练得到的两个开放权重推理模型 gpt-oss-safeguard-120b 和 20b，用于依据给定政策对文本分类，并说明其许可、推理强度选项及结构化输出支持。页面概述报告将原始模型作为基线进行安全评估，强调聊天安全与多语言测试不直接衡量政策分类表现，也不建议将这两个模型作为面向终端用户的核心交互模型。

**阅读价值：**有助于判断政策驱动内容分类是否符合模型定位，并在阅读技术报告时区分分类能力与聊天场景安全指标。

**证据与限制：**所给页面仅为报告简介，没有具体评测分数或实验细节；未新增生物或网络安全训练数据及沿用原模型风险分析，是官方说明，不是此处展示的新实验证据。

[原文](https://openai.com/index/gpt-oss-safeguard-technical-report)
