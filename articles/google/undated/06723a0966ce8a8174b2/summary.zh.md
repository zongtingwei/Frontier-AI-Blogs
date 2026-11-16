---
article_id: 06723a0966ce8a8174b2
source_content_hash: 81176b27652b7bc6dce746de7d668bd9320efbce3e5ecaad5553ed2a9103f44f
generated_at: '2026-11-16T15:49:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 81176b27652b7bc6dce7
source_anchor: Gemini 2.5 Pro was trained using Google's Tensor Processing Units (TPUs)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:56+00:00'
  source_content_hash: 81176b27652b7bc6dce746de7d668bd9320efbce3e5ecaad5553ed2a9103f44f
  reading_scope: full_text
---

# Gemini 2.5 Pro 模型卡：架构、基准与前沿安全评估

报告介绍 Gemini 2.5 Pro（2025年6月27日更新，覆盖 GA、Preview 05-06 与 Experimental 03-25 三个版本）：一个原生多模态的稀疏混合专家推理模型，支持文本、图像、音频、视频输入，上下文窗口1M token，输出64K token，用TPU训练，软件为JAX与ML Pathways。知识截止日期为2025年1月。基准评测显示其在推理、数学、代码、事实性与长上下文等任务上表现较强，如GPQA diamond 86.4%、AIME 2025 88.0%、MRCR v2（8-needle）128k平均58.0%，并与OpenAI o3、Claude 4、Grok 3、DeepSeek R1等对比；非Gemini模型分数多来自厂商自报，脚手架不同。安全方面，与Gemini 1.5 Pro 002相比，GA版文本与多语言安全违规略降、图像到文本违规略升，语气与指令遵循大幅改善（分别+18.4%与+14.8%）。前沿安全框架（FSF）评估覆盖CBRN、网络安全、机器学习研发与欺骗性对齐四个领域，各版本均未达任何关键能力等级（CCL），但Cyber Uplift Level 1达到早期预警阈值，官方因此加强测试频率与缓解措施。已知局限包括幻觉、因果与反事实推理限制，以及过度拒答。

**阅读价值：**可用于了解该模型当时的输入输出规格、训练数据与硬件、与竞品的基准对比方法（含pass@1、单次/多次尝试设置），以及FSF关键能力等级评估的流程和结果，为模型选型和安全部署决策提供官方依据。

**证据与限制：**非Gemini模型分数多为厂商自报且脚手架与基础设施不同，不保证可比；MRCR v2方法相比此前版本有变更；Claude Opus 4与DeepSeek R1在部分基准未能获得可靠分数；GA版的Deceptive Alignment评估尚未完成；安全评测为自动化评测结果，且评测方法已改进，与旧模型卡数字不直接可比。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Pro-Model-Card.pdf)
