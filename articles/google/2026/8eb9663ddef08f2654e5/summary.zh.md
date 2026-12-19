---
article_id: 8eb9663ddef08f2654e5
source_content_hash: ef3d09cafaeb26515901249a47161272f890fb5f9378a70fbfa2c1d71dffcdc0
generated_at: '2026-12-19T06:55:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ef3d09cafaeb26515901
source_anchor: 'We found that we could not rule out the

  Biological or Cybersecurity CCLs for Gemini Helium.'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:55:16+00:00'
  source_content_hash: ef3d09cafaeb26515901249a47161272f890fb5f9378a70fbfa2c1d71dffcdc0
  reading_scope: full_text
---

# Gemini Helium Model Card：面向高吞吐任务的 Gemini Hydrogen 衍生模型报告

报告介绍 Gemini Helium，一个由 Gemini 4 Hydrogen 适配而来的模型，定位为在高吞吐、延迟敏感负载、并行子代理和日常复杂任务中兼顾智能、速度与效率，官方称其在可配置思考级别下以更少输出 token 和更低成本超过 Gemini Hydrogen。输入支持文本、图像、音频和视频，输入输出合并上下文窗口最高 1M token，默认同步输出 128K，后台长解码可达 1M。模型通过 Gemini 应用、Gemini API、Google AI Studio、Google Antigravity、搜索 AI Mode 及部分 Workspace 功能分发。评测覆盖通用能力、代理编码、知识工作、多模态理解、长上下文和科学推理，但具体分数以外部链接为准，报告内仅给出与 Hydrogen 对比的安全评估差值：文生文安全 0.00pp、多语言安全 -0.40pp、图像生文安全 +3.50pp、语气 -2.00pp、不当拒绝 -6.00pp（该指标越低越好）。知识截止为 2026 年 3 月。

**阅读价值：**可用于了解该模型的定位、上下文与输出上限、分发渠道、与 Hydrogen 的安全指标差异，以及部署前评估的框架；开发者可据此判断其是否适合高并发、多步代理编码等场景。

**证据与限制：**报告为官方自述，性能表述（如优于 Hydrogen）未经第三方验证；评测基准具体分数未在报告内列出，需另查链接。安全评估部分段落提及基于 Gemini Argon 的 FSF（2026 年 4 月）评估，且报告承认无法排除 Gemini Helium 的 Biological 与 Cybersecurity CCL，即生物和网络安全关键能力阈值风险未能排除，仅靠持续缓解措施控制。模型可能有幻觉、越狱风险、偶发超时，且高思考级别下 token 消耗更高；多个章节（架构、训练数据、硬件、可接受使用）仅指向 Hydrogen 模型卡，未提供独立信息。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Helium-Model-Card.pdf)
