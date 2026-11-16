---
article_id: fc87bfb1eae70784e558
source_content_hash: 8c4ff003c9f1136ca5e66eee79638b1f72cc12f3273917eb9c48213b5c16cce1
generated_at: '2026-11-16T15:47:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8c4ff003c9f1136ca5e6
source_anchor: Gemma 4 models are multimodal, handling text and image input (with
  audio supported on E2B, E4B, and 12B models) and generating text output
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:02+00:00'
  source_content_hash: 8c4ff003c9f1136ca5e66eee79638b1f72cc12f3273917eb9c48213b5c16cce1
  reading_scope: full_text
---

# Gemma 4 模型卡：多模态开源模型系列技术规格与评测

报告介绍 Google DeepMind 的 Gemma 4 开源模型系列，含五个规格：E2B、E4B、12B Unified、26B A4B（MoE）和 31B，覆盖 Dense 与 Mixture-of-Experts 架构。模型支持文本与图像输入（E2B、E4B、12B 原生支持音频），生成文本输出，上下文窗口为 128K（小型）至 256K（中大型），预训练数据含 140+ 语言，截止日期为 2025 年 1 月。架构上采用局部滑窗注意力与全局注意力混合机制，全局层使用统一 Keys/Values 和 p-RoPE；E2B/E4B 采用 Per-Layer Embeddings（PLE）降低有效参数量；12B 采用无编码器统一架构，将原始图像块和音频波形经线性层直接投影到 LLM 嵌入空间。评测（指令微调版）显示 31B 在 MMLU Pro 达 85.2%、AIME 2026 无工具达 89.2%、LiveCodeBench v6 达 80.0%、Codeforces ELO 2150；26B A4B 总参数 25.2B、激活参数仅 3.8B，推理速度接近 4B 模型。报告还给出采样参数（temperature=1.0、top_p=0.95、top_k=64）、思考模式控制 token（<|think|>）、图像 token 预算（70–1120）、音频最长 30 秒、视频最长 60 秒等使用建议。安全评测称相对 Gemma 3 在各内容安全类别有显著改进，测试未启用安全过滤器。

**阅读价值：**为开发者选择和部署 Gemma 4 提供关键规格依据：可按部署环境（手机/笔记本/服务器）选型号，了解 PLE、MoE 激活参数、无编码器统一架构的实际含义；采样参数、思考模式 token、模态输入顺序、图像 token 预算和音视频长度限制可直接用于调优推理配置。

**证据与限制：**评测结果为 Google 官方自报，未含独立第三方复现；部分音频基准（CoVoST、FLEURS）排除中文；HLE 分数很低（31B 无工具 19.5%），长上下文 MRCR v2 128k 最好仅 66.4%，长上下文与多步推理能力仍有边界。安全性改进为厂商自评。报告为发布时信息，知识截止 2025 年 1 月，模型可能生成错误或过时事实。

[原文](https://ai.google.dev/gemma/docs/core/model_card_4)
