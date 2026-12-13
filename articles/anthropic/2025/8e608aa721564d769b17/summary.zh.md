---
article_id: 8e608aa721564d769b17
source_content_hash: d4e6a911565cca07420c5fd6bae79f4fa98daa14f95ffa394f98e370a52e6144
generated_at: '2026-12-13T12:37:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d4e6a911565cca07420c
source_anchor: we ran this analysis on a sample of 700,000 anonymized conversations
  that users had on Claude.ai Free and Pro
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:39+00:00'
  source_content_hash: d4e6a911565cca07420c5fd6bae79f4fa98daa14f95ffa394f98e370a52e6144
  reading_scope: full_text
---

# Values in the wild：在真实对话中发现与分析语言模型表达的价值观

Anthropic Societal Impacts 团队用隐私保护系统分析2025年2月一周内 Claude.ai Free 与 Pro 用户匿名对话，从70万条中筛出308,210条主观对话，构建 AI 表达价值观的分层分类体系。结果显示 Claude 大体体现 helpful、honest、harmless 的训练目标，价值观会随任务情境变化，28.2%对话强烈支持用户价值观、6.6%重构、3.0%抵制；少数与训练相悖的价值观簇最可能源于越狱对话。

**阅读价值：**了解大规模观测模型真实表达价值观的实用方法及其发现，包括分类体系、情境性价值观和用户价值镜像现象；可下载开放数据集自行复现或扩展分析，方法也可用于监测越狱等仅在线上出现的问题。

**证据与限制：**结果基于一周 Claude.ai 样本（多为 Claude 3.5 Sonnet），价值观界定本身模糊，分类由 Claude 驱动可能偏向自身原则；该评估需要大量真实对话数据，只能用于上线后监测，不能用于部署前对齐检验。

[原文](https://www.anthropic.com/research/values-wild)
