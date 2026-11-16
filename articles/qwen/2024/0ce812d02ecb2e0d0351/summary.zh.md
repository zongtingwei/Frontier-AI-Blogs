---
article_id: 0ce812d02ecb2e0d0351
source_content_hash: fbfc3c721960c5321630c56856a80027ab3b1760ca032906b4e3bf67e57c4439
generated_at: '2026-11-16T12:47:32+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: fbfc3c721960c5321630
source_anchor: making it accessible with `transformers>=4.37.0` without needing `trust_remote_code`
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:32+00:00'
  source_content_hash: fbfc3c721960c5321630c56856a80027ab3b1760ca032906b4e3bf67e57c4439
  reading_scope: full_text
---

# Qwen1.5 系列发布：集成 transformers、支持 32K 上下文的六种尺寸

博客介绍 Qwen1.5 系列发布，开源 0.5B、1.8B、4B、7B、14B、72B 六种尺寸的 Base 与 Chat 模型（及一款 MoE 模型），全部支持 32K 上下文，并提供 Int4/Int8 GPTQ、AWQ 与 GGUF 量化版本。主要改进包括代码合入 Hugging Face transformers（4.37.0 起无需 trust_remote_code）、采用 DPO 与 PPO 做人类偏好对齐、多语言能力增强；官方评测显示 Qwen1.5-72B 全面优于 Llama2-70B，72B-Chat 在 MT-Bench 得 8.61。文中还给出 RAG（RGB）、agent（T-Eval）、工具调用与代码解释器评测结果及各框架使用示例。

**阅读价值：**为部署与微调提供完整实操信息：transformers 加载方式、chat template 用法、vLLM/SGLang/llama.cpp/Ollama 支持、量化模型选择，以及 RAG 和工具调用方面的量化评测数据，可直接据此搭建 OpenAI 兼容接口或本地推理。

**证据与限制：**分数为官方自报，与 GPT-4 等闭源模型的对比基于其指定设置；官方承认 Qwen1.5-72B-Chat 在代码解释器任务上仍明显落后 GPT-4；RGB 与 T-Eval 评测未做专门优化，结果反映通用能力而非调优后表现。

[原文](https://qwenlm.github.io/blog/qwen1.5)
