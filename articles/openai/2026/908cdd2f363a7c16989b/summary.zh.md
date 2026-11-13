---
article_id: 908cdd2f363a7c16989b
source_content_hash: d4d1a2275616ea2b0d55185b80431d31a9339e6deb2229f847b4b5b2f3946ec2
generated_at: '2026-11-13T14:56:55+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d4d1a2275616ea2b0d55
source_anchor: Sunburst produced fewer violative images post-moderation than its corresponding
  GPT-Images-2.5 baseline
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:56:55+00:00'
  source_content_hash: d4d1a2275616ea2b0d55185b80431d31a9339e6deb2229f847b4b5b2f3946ec2
---

# ChatGPT Images 2.6 系统卡：Sunburst 与 Flare 图像模型安全评估

报告介绍 ChatGPT Images 2.6 的两个模型 GPT-Image-2.6 Sunburst 与 Flare，改进编辑一致性、细节保留、草图与图像标注响应，并新增 GIF 生成、图片标记及 API 端 SVG 输出，Flare 面向更快生成并支持可配置推理强度。安全栈沿用 2.5 的多层防护：上游 LLM 政策检查、下游安全推理模型对输入输出双向阻断，另加针对 GIF 的专项规则与 CSAM 同步分类。在 3,077 条对抗性提示的自动化评测中，Sunburst 未拦截违规输出率由 1.92% 降至 1.72%；Flare 由 1.49% 升至 2.14%，均无统计显著性，Flare 审查前不违规率显著下降。GIF 防护在违规 GIF 评测集上总体召回 77.7%。Preparedness 评估显示两模型均未越过 Bio High 或 Cyber High 阈值，但按预防原则仍施加 High 生物能力级别的缓解措施。出处工具包括 C2PA 元数据与 Google DeepMind SynthID 不可见水印。

**阅读价值：**了解 2.6 版图像模型的新功能（GIF 生成、SVG 输出、可配置推理强度）、分层安全架构设计，以及对抗评测的具体数字，可用于对比前代模型的安全表现或评估 GIF 等新功能的风险边界。

**证据与限制：**安全评测基于固定的 3,077 条对抗性提示与自动评分，不代表真实生产流量中违规请求或输出的频率；GIF 召回率仅针对针对性构造的违规 GIF 集，运动类违规仍难以全部检测；Preparedness 结果通过图像中渲染答案的方式改编自文本评测；报告日期为 2026-11-04，安全栈描述基于当时配置。

[原文](https://deploymentsafety.openai.com/chatgpt-images-2-6/chatgpt-images-2-6.pdf)
