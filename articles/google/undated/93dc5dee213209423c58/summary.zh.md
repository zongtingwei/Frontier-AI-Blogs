---
article_id: 93dc5dee213209423c58
source_content_hash: 383119d315e16417464bc6e0cc74bf9617ac39c9a484c6566fbc65277c6f4306
generated_at: '2026-11-19T05:32:13+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 383119d315e16417464b
source_anchor: "long-running agent workflows\n\n   ●​\n   complex, tool-heavy tasks\n\
  \n   ●​\n   fast, disciplined execution on its own"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:32:13+00:00'
  source_content_hash: 383119d315e16417464bc6e0cc74bf9617ac39c9a484c6566fbc65277c6f4306
  reading_scope: full_text
---

# Gemini 4 Neon 模型卡：面向复杂编码与企业工作流的中端模型

报告介绍 Gemini 4 Neon，一款由 Gemini 4 Carbon 适配而来的模型，定位在 Carbon（长周期复杂项目）与 Hydrogen（快速日常执行）之间，面向复杂编码、分析推理和生产级企业工作流，强调在深度与效率间平衡。模型支持文本、图像、音频和视频输入，统一上下文窗口最高 1M tokens，默认同步输出 64K tokens，可通过后台长解码扩展至 1M；训练数据、架构、硬件等细节沿用 Gemini 4 Carbon 模型卡。发布于 2026 年 11 月，通过 Gemini app、Gemini API、Google AI Studio 等渠道分发。评测覆盖代理式编码、知识工作、计算机使用、多模态理解、科学与数学及推理，具体分数见官方评测页面。安全方面，内部自动评测显示其与 Gemini 4 Hydrogen 在文本、多语言和图像内容安全上表现相当（差异分别为 0.00pp、-0.40pp、+1.90pp），拒绝语气提升 1.25pp，无理由拒绝降低 3.00pp。MCC 评估显示其通用能力较 Gemini 4 Argon 有提升但低于 MCC 阈值，故沿用 Argon 的 T/CCL 判定：生物与网络安全 CCL 不能排除，CBRN-uplift TCL、有害操纵与 ML R&D 相关 CCL 均未达到，Loss of Control 隐蔽性与情境意识 TCL 不能排除。知识截止为 2026 年 3 月。

**阅读价值：**帮助用户了解该模型的能力定位、上下文与输出限制、适用场景（长时程代理工作流、工具密集型任务、网络安全防御、代码库迭代调试、多模态知识工作）以及安全评测与前沿安全风险判定结论，便于选型与风险评估。

**证据与限制：**报告为自动评测结果，非人工评测或红队测试；基准测试具体数值未在本卡内列出；架构、训练数据、硬件等细节引用 Gemini 4 Carbon 模型卡，本卡未展开；完整安全与安全报告当时标注“即将发布”；产品与评测数据反映 2026 年 11 月发布时的状态。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf)
