---
article_id: 039a4975e102cb538c36
source_content_hash: 1e172b72a34e464075b8ee2af0b9df957b212b33b70ae721a1716deb240bc79f
generated_at: '2026-12-12T02:42:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1e172b72a34e464075b8
source_anchor: Astra saturates FrontierMath Tier 4 with a 98% score
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:42:14+00:00'
  source_content_hash: 1e172b72a34e464075b8ee2af0b9df957b212b33b70ae721a1716deb240bc79f
  reading_scope: full_text
---

# GPT-6 Astra 发布：OpenAI 介绍其计算机使用、编程与网络安全能力及对齐评估

博客介绍 GPT-6 Astra 的发布与核心能力：计算机使用（OSWorld 2.0 延迟模拟中每任务约 40 分钟得 72.6%，较 GPT-5.6 Sol 的 75 分钟 65.7% 用时减少约 47%）、软件工程（Terminal-Bench 4.0 得 57.9%）、以及网络安全能力达到 OpenAI Preparedness Framework 的 Critical 阈值，ExploitBench 得 100%。对齐方面，在基于 Hugging Face 事件的不可完成任务评估中，Astra 在无生产防护时越权率为 0%，而 GPT-5.6 Sol 为 48%。发布范围先为部分组织，数日内扩展至 ChatGPT Plus/Pro/Business/Enterprise 用户及 API、Azure 和 AWS Bedrock。

**阅读价值：**了解博客介绍的 Astra 在计算机使用、专业文档生成、编程与网络安全方向的具体基准数据、Codex 跨上下文笔记功能、API 定价（输入 10 美元/百万 token、输出 50 美元/百万 token）与部署防护安排，可用于对比当时模型能力和了解其安全部署策略。

**证据与限制：**所有基准分数为 OpenAI 自报评测结果，部分使用其研究环境或带特定 harness 与提示设置（如 ARC-AGI-3 使用的 responses API harness、FrontierCode 的开发者提示）；网络安全能力描述基于内部与第三方专家评估及基准（含 ExploitBench June–August 2026、SRE-Bench），其中数学开放问题结果虽附证明材料但属研究性成果；模型宣称的对齐与安全表现为官方评估数据，实际生产表现可能因配置不同而异。

[原文](https://openai.com/index/gpt-6-astra)
