---
article_id: 1867674ae34622028498
source_content_hash: a18f897af430ecf6e3e3c6dd6442c12ca0f80430861aafb34dc072551ab7ae3e
generated_at: '2026-11-16T15:49:44+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a18f897af430ecf6e3e3
source_anchor: 'delivering performance advancements across software engineering and
  agentic

  knowledge workflows'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:44+00:00'
  source_content_hash: a18f897af430ecf6e3e3c6dd6442c12ca0f80430861aafb34dc072551ab7ae3e
  reading_scope: full_text
---

# Gemini 3.8 Flash 模型卡

报告介绍 Gemini 3.8 Flash，为 Gemini 3 系列中基于 Gemini 3.7 Flash 的迭代版本，重点是软件工程与 agentic 知识工作流的性能提升，并继续支持可自定义 effort 级别以平衡质量、成本与延迟。输入支持文本、图像、音频和视频，上下文窗口最高 1M token，输出为文本、上限 64K token；架构、训练数据、硬件与软件细节均沿用 Gemini 3.7 Flash 模型卡，未在本报告中展开。评测覆盖编程、知识工作、多模态、长上下文、计算机使用与科学推理等基准，但报告中的结果表格未附具体分数，细节见官方评测方法页面。安全评估方面，开发期自动化评测显示其整体安全与语气表现与 3.7 Flash 相近：Text to Text Safety 为 -0.4pp、Multilingual Safety 为 +5.4pp（两者越低越好）、Image to Text Safety 为 0.0pp、Tone 为 +0.2pp、Unjustified-refusals 为 +1.1pp；多语言安全相对 3.7 Flash 略有回退，人工复核确认多数损失为误报或非严重内容。专家团队红队测试显示儿童安全达到发布门槛，与 3.7 Flash 相比安全表现相似或更好，并与 Gemini 3.1 Pro 对比未发现严重问题。按 2026 年 4 月版 Frontier Safety Framework，报告判断其不太可能达到任何 Tracked or Critical Capability Levels。已知限制包括幻觉、越狱抵抗持续改进中、偶发慢速或超时、高 effort 级别下可能消耗更多 token，知识截止日期为 2026 年 3 月但部分领域仅至 2025 年 1 月。

**阅读价值：**帮助开发者和企业在接入或部署该模型前了解其定位、输入输出规格（1M 上下文、64K 输出、可调 effort）、分发渠道、与 3.7 Flash 的安全评测对比数值及知识截止等边界，便于评估适用场景与风险。

**证据与限制：**本报告未列出基准测试具体分数，性能细节需查阅外部评测方法页；架构、训练数据、可接受使用等大量内容仅引用 Gemini 3.7 Flash 模型卡，未在本报告中给出；安全评测为自动化评估而非人工或红队全覆盖，且评测方法已更新、分数不与此前模型卡直接可比；模型卡发布于 2026 年 9 月，内容反映当时状态，可能随模型更新而修订。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-8-Flash-Model-Card.pdf)
