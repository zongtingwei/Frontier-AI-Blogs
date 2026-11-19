---
article_id: e3d9e8655d5cd6708308
source_content_hash: 7247ef854a7c73c9bbc75c044db03fc318fce00b3421e5e59fb423fa1754db84
generated_at: '2026-11-19T05:31:47+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7247ef854a7c73c9bbc7
source_anchor: 'Gemma models demonstrate strong performance across

  academic benchmarks for language understanding, reasoning, and safety'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:31:47+00:00'
  source_content_hash: 7247ef854a7c73c9bbc75c044db03fc318fce00b3421e5e59fb423fa1754db84
  reading_scope: full_text
---

# Gemma 技术报告：基于 Gemini 研究的 2B/7B 开源模型

报告介绍 Gemma，一组基于 Gemini 研究与技术的轻量开源文本模型，含 2B 与 7B 两种规模，分别面向 CPU/端侧与 GPU/TPU 部署，并附预训练与指令微调（SFT+RLHF）检查点及开源推理代码。模型基于 transformer decoder，上下文长度 8192 tokens，采用 RoPE、GeGLU、RMSNorm 等技术，2B 用 multi-query attention、7B 用 multi-head attention；分别在约 3T 和 6T 主要英文 token（网页、数学、代码）上训练，数据经质量、安全与个人信息过滤，并用 SentencePiece 256k 词表。训练使用 TPUv5e（7B 共 4096 芯片），估算预训练碳排放约 131 tCO2eq。评测显示 Gemma 7B 在 18 项文本基准中的 11 项超过同规模开源模型，MMLU 64.3、MBPP 44.4、GSM8K 46.4、HumanEval 32.3；在约 1000 个指令跟随提示上 Gemma 7B IT 对 Mistral v0.2 7B Instruct 的胜率为 61.2%，2B IT 为 45%。报告还评估记忆化、敏感与个人数据泄漏，并用多个安全基准测试偏见与毒性。

**阅读价值：**可用于了解 Gemma 的架构细节、训练数据与配方、评测方法及安全评估流程；对比较同规模开源模型性能、复现指令微调与 RLHF 流程、或研究开放模型的安全与记忆化评估具有直接参考价值。

**证据与限制：**结果为 Google DeepMind 自报，训练数据与部分细节未完全公开；LLaMA-2 数值引自已发表结果而非复测；人类偏好评测基于约 1000/400 个 held-out 提示的胜率比较；安全与记忆化指标依赖特定基准与工具（存在误报可能），不等于实际部署中的全面安全性；报告发布于 2024-02-21，不涉及后续版本。

[原文](https://storage.googleapis.com/deepmind-media/gemma/gemma-report.pdf)
