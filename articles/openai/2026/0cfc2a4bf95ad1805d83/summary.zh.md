---
article_id: 0cfc2a4bf95ad1805d83
source_content_hash: b7805d980d6e7d5dee55a6a9cddf748c5530d972f2060bb6b71d9f1b3d073ed2
generated_at: '2026-11-13T14:56:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b7805d980d6e7d5dee55
source_anchor: 'we have protections in place to

  help prevent them from reaching users'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:56:54+00:00'
  source_content_hash: b7805d980d6e7d5dee55a6a9cddf748c5530d972f2060bb6b71d9f1b3d073ed2
---

# ChatGPT Images 2.5 系统卡：图像生成安全评测与防护

报告介绍 ChatGPT Images 2.5（含 GPT-Image-2.5-Sunburst 与 GPT-Image-2.5-Flare 两个模型），强调图像编辑一致性、信息图准确性与布局改善，支持基于草图的生成、模板和共享提示词。安全栈沿用 ChatGPT Images 2.0 基础并针对更强真实感带来的深度伪造风险增加防护：上游 LLM 政策检查拒绝违规请求，下游由安全推理模型监视输入与输出并阻断违规内容。自动化对抗评测（针对暴力、性内容、仇恨、极端主义、自残、政治、滥用等类别）显示，Sunburst 与 Flare 的最终未检出违规率分别为 1.09% 与 1.41%，基线 ChatGPT Images 2.0 为 1.64%；多数类别的 SafeGeneration 提升达到统计显著（McNemar 检验，p<0.05，未做多比较校正），但未检出违规率的差异均未达显著。Preparedness Framework 评估显示两模型均未跨越 Bio High 或 Cyber High 阈值；报告仍按生物风险 High 采取预防性缓解，包括用安全推理模型在图像输入与输出层实时阻断生物风险内容，以及离线对话审查与账号处置。溯源方面延续 C2PA 元数据合规承诺，并通过 Google DeepMind 的 SynthID 在 ChatGPT、Codex 与 OpenAI API 中加入不可见水印作为补充。

**阅读价值：**可了解图像生成模型的分层安全架构（上游拒绝、输入/输出阻断、最终输出审查）与按政策类别的量化评测方法，以及针对图像模态改编生物与网络能力评测的思路；对设计图像模型安全评估、水印与溯源方案有参考价值。

**证据与限制：**评测基于专门设计的对抗提示集，不代表生产流量中违规请求的出现频率；自动化政策标签可能含错误，各类别样本量差异影响统计精度；结果仅适用于所评测的模型与防护配置。阻断率与未检出率为自动化评测结果，Preparedness 能力评估亦为 OpenAI 自报，未经第三方验证。

[原文](https://deploymentsafety.openai.com/chatgpt-images-2-5/chatgpt-images-2-5.pdf)
