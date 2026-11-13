---
article_id: 3e7b451fef41d7d17df6
source_content_hash: 8cf71ef8c8c3e44cb851f7074bbbd3943558d7fa619734d706293dd3284b921e
generated_at: '2026-11-13T14:57:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8cf71ef8c8c3e44cb851
source_anchor: Sora 2 is our new state of the art video and audio generation model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:57:07+00:00'
  source_content_hash: 8cf71ef8c8c3e44cb851f7074bbbd3943558d7fa619734d706293dd3284b921e
---

# Sora 2 System Card：视频音频生成模型的安全框架与评测报告

报告介绍 Sora 2，OpenAI 的新一代视频与音频生成模型，称其在物理准确性、真实感、音画同步、可控性和风格范围上较前代提升。安全方面，报告描述多层安全栈：多模态审核分类器对输入提示和输出视频帧、音频转写进行拦截，包括 CSAM 分类器与自训练的内容政策推理监控模型；对疑似未成年用户施加更严格阈值，13 岁以下禁止使用。来源溯源措施包括所有资产嵌入 C2PA 元数据、下载视频加可见动态水印及内部检测工具。首发限制包括不支持 video-to-video、不支持生成公众人物的文生视频、真实人物生成默认拦截（除非通过 cameo 功能获得明确同意）。红队测试覆盖性内容、极端主义、自残、暴力、政治劝说等类别。安全评测使用数千条对抗性提示，按类别给出拦截召回率（not_unsafe）与误拒率指标（not_overrefuse），如自残类 not_unsafe 为 99.70%、not_overrefuse 为 94.60%，暴力血腥类分别为 95.10% 和 97.00%。

**阅读价值：**了解 Sora 2 发布时的能力范围、部署限制（如真实人物与未成年人相关限制）、内容安全架构设计及各类别安全评测数值，可用于研究生成式视频产品的风险治理与审核系统设计。

**证据与限制：**报告由 OpenAI 自行发布，安全评测结果为官方自报的自动化评测指标，未经第三方验证；具体缓解措施注明可能随迭代部署调整，模型能力描述未附公开基准数据。

[原文](https://cdn.openai.com/pdf/50d5973c-c4ff-4c2d-986f-c72b5d0ff069/sora_2_system_card.pdf)
