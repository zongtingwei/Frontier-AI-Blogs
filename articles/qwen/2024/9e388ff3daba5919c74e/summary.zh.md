---
article_id: 9e388ff3daba5919c74e
source_content_hash: 10db3e8234caa33eb4240bd2f4a24bda140a749dfd87d820f640acea4d3c4b95
generated_at: '2026-11-16T13:02:08+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 10db3e8234caa33eb424
source_anchor: Our latest release features the LLMs Qwen2.5, along with specialized
  models for coding
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:08+00:00'
  source_content_hash: 10db3e8234caa33eb4240bd2f4a24bda140a749dfd87d820f640acea4d3c4b95
  reading_scope: full_text
---

# Qwen2.5：一组基础模型与专业模型

博客发布 Qwen2.5、Qwen2.5-Coder 和 Qwen2.5-Math，并开放多个参数规模及 Qwen2-VL-72B；Qwen2.5 使用最多18万亿 token 预训练，支持最长128K上下文和超过29种语言，改进了指令遵循、长文本、结构化数据及 JSON 输出。Qwen2.5-Coder 使用5.5万亿代码相关 token，Qwen2.5-Math 支持中英文及 CoT、PoT、TIR；博客还给出与其他模型的基准比较和 Transformers、vLLM 等部署方式。

**阅读价值：**可据任务选择通用、代码或数学专用模型，并参考博客提供的 Hugging Face、vLLM、Ollama 和工具调用配置进行本地或服务化部署。

**证据与限制：**性能数字来自博客所列基准、模型版本和官方比较；3B与72B版本的开源许可例外于 Apache 2.0，API 模型和开源权重的可用方式不同，不能将自报评测直接视为所有实际任务表现。

[原文](https://qwenlm.github.io/blog/qwen2.5)
