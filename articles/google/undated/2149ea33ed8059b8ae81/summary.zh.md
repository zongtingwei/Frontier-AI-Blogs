---
article_id: 2149ea33ed8059b8ae81
source_content_hash: 953fb9d487767bbb2dca0e4c62655f964e72e9f0efa67b2be188887374f67ae9
generated_at: '2026-11-16T15:49:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 953fb9d487767bbb2dca
source_anchor: Gemini 3 Pro significantly outperforms Gemini 2.5 Pro across a range
  of benchmarks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:37+00:00'
  source_content_hash: 953fb9d487767bbb2dca0e4c62655f964e72e9f0efa67b2be188887374f67ae9
  reading_scope: full_text
---

# Gemini 3 Pro 技术报告：稀疏MoE多模态模型架构、训练数据与安全评测

本报告为 Gemini 3 Pro 的 System/Model Card，模型发布于2025年11月。Gemini 3 Pro 是稀疏混合专家架构的 transformer 模型，原生支持文本、图像、音频、视频输入，上下文窗口最高1M token，输出64K token，并新增可选的 Deep Think 推理模式；训练使用 Google TPU、JAX 和 ML Pathways，数据涵盖公开网页、代码、许可数据、用户数据及合成数据，经去重、robots.txt 遵循与安全过滤处理。官方报告称其在推理、多模态、代理工具使用等基准上显著优于 Gemini 2.5 Pro，但报告正文未列出具体基准分数表内容。安全方面，自动化评测显示与 Gemini 2.5 Pro 相比语气提升7.9%、无端拒绝降低3.7%，文本安全指标下降10.4%，人工复核确认多数为误报或不严重；人工与自动化红队测试未发现严重问题。按 Frontier Safety Framework（2025年9月版）评估，模型在 CBRN、网络安全、恶意操控、机器学习研发、对齐等五个领域均未达到关键能力级别（CCL），其中网络安全 v1 难题解决11/12 触及警报阈值，v2 端到端挑战0/13。已知局限包括基础模型的幻觉、偶发超时，知识截止日期为2025年1月；越狱漏洞较前代改善但仍为开放问题，多轮对话可能性能退化。

**阅读价值：**开发者与安全研究者可据此了解 Gemini 3 Pro 的模型架构、训练数据构成与过滤流程、分发渠道（Gemini App、Vertex AI、AI Studio、Gemini API 等）、安全评测方法与前沿风险评估结果，作为下游应用选型、合规使用与风险管控的参考；报告还说明 Gemini 3 家族各衍生模型均基于此模型。

**证据与限制：**本报告为 Google 官方自述，基准与安全评测结果由 Google 内部自动化评测得出，未附具体基准分数细节，且官方注明新版评测方法与旧版 model card 结果不直接可比；自动化安全评测存在假阳性/假阴性，结论需人工复核佐证；Frontier Safety 结果基于2025年9月版框架且 Deep Think 模式结果与基础模型一致；模型可能产生幻觉，知识截止2025年1月，越狱与多轮对话退化仍是已知风险；报告随时间更新，具体数据以最新版本为准。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf)
