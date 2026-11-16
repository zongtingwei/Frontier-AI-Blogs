---
article_id: 573bb749aa5bbf551798
source_content_hash: 3c06cb6f46b8cf5955998338f637615efd43e77449ed6453dfd953626ae8b564
generated_at: '2026-11-16T15:47:18+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3c06cb6f46b8cf595599
source_anchor: 'delivers better coding,

  knowledge work, and multimodal performance, while providing better token-efficiency
  than'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:17+00:00'
  source_content_hash: 3c06cb6f46b8cf5955998338f637615efd43e77449ed6453dfd953626ae8b564
  reading_scope: full_text
---

# Gemini 3.6 Flash 模型卡：多模态推理模型的技术报告

报告介绍 Gemini 3.6 Flash，为 Gemini 3 系列中基于 Gemini 3.5 Flash 的原生多模态推理模型，定位为兼顾编码、知识工作与多模态性能且比 3.5 Flash 更省 token 的主力模型。输入支持文本、图像、音频、视频，上下文窗口最高 1M token，输出为 64K token 文本；架构、训练数据与软硬件细节均指向 Gemini 3.5 Flash 模型卡。模型于 2026 年 7 月发布，通过 Gemini App、Google AI Studio、Gemini API 等渠道分发。评测覆盖推理、编码、agentic、多模态与长上下文基准，但报告正文未列出具体基准分数。安全方面：自动评测显示相比 3.5 Flash，多语言安全违规率降低 5.45%，文本安全降低 1.35%，图像安全持平，无依据拒答增加 0.25%（更低更好），语气回归 3.31%；人工复查确认多数损失为误报或不严重。儿童安全与内容安全通过发布阈值；Frontier Safety 评估依据 Gemini 3.1 Pro 结果判断其不太可能达到任何 Critical Capability Levels，网络攻击领域额外测试后仍低于 cyber CCL。已知局限包括幻觉、知识截止日期为 2026 年 3 月（部分领域仅到 2025 年 1 月）、偶发超时，并加强了越狱与 CBRN/网络滥用防护。

**阅读价值：**可了解该模型当时的输入输出规格（1M 上下文、64K 输出）、分发渠道、与 3.5 Flash 的安全评测对比数据（如多语言安全降低 5.45%）及 Frontier Safety 评估结论，用于选型、合规审查与安全风险评估。

**证据与限制：**报告未列出推理、编码等基准的具体分数，仅链接外部评测方法页；安全评测为自动化结果而非人工评测或红队测试，且评测集经过改进、与以往模型卡结果不直接可比；Frontier Safety 结论部分基于 Gemini 3.1 Pro 的间接推断；架构与训练数据细节需另查 Gemini 3.5 Flash 模型卡。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-6-Flash-Model-Card.pdf)
