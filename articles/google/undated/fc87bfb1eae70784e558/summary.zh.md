---
article_id: fc87bfb1eae70784e558
source_content_hash: 5ca31cfd2b30c74142590ec519fdeb54d302ec67f1c40a1a558c347c4ab82077
generated_at: '2026-11-24T06:25:30+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5ca31cfd2b30c7414259
source_anchor: Gemma 4 models are multimodal, handling text and image input (with
  audio supported on E2B, E4B, and 12B models) and generating text output
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:25:29+00:00'
  source_content_hash: 5ca31cfd2b30c74142590ec519fdeb54d302ec67f1c40a1a558c347c4ab82077
  reading_scope: full_text
---

# Gemma 4 模型卡：开源多模态模型家族的架构、基准与安全说明

报告介绍 Google DeepMind 的 Gemma 4 开源多模态模型家族，含预训练与指令微调两种变体，五个规格：E2B（有效参数 2.3B）、E4B（4.5B）、12B Unified、26B A4B MoE（总参数 25.2B、激活 3.8B）和 31B Dense，采用 Apache 2.0 许可。模型支持文本、图像输入并生成文本，E2B、E4B 和 12B 另支持音频；小模型上下文窗口 128K，中模型 256K，词表 262K，预训练数据覆盖 140 多种语言，截止日期为 2025 年 1 月。架构上使用局部滑动窗口与全局注意力交替的混合机制，全局层采用统一 KV 和 Proportional RoPE（p-RoPE）；小模型用 Per-Layer Embeddings（PLE）提升设备端部署效率，12B 采用无编码器统一架构，直接将图像块和音频波形经线性层投影到嵌入空间。所有模型具备可配置思考模式，原生支持 system 角色与函数调用。基准测试（指令微调模型）显示 31B 在 MMLU Pro 85.2%、AIME 2026 无工具 89.2%、LiveCodeBench v6 80.0%、GPQA Diamond 84.3%、MMMU Pro 76.9%；MoE 模型推理速度接近 4B 参数量级。报告还给出推荐采样参数（temperature=1.0、top_p=0.95、top_k=64）、思考模式控制 token、多模态输入顺序建议、图像视觉 token 预算（70 至 1120）等最佳实践，音频最长 30 秒，视频以每秒一帧计最长 60 秒。安全评估涵盖 CSAM、危险内容等类别，报告称较 Gemma 3 显著改善且过度拒绝率低。

**阅读价值：**开发者可据此选择部署规格（手机到服务器）、配置思考模式与采样参数、按任务调整视觉 token 预算，并依据基准表比较各规格在推理、代码、视觉与长文本任务上的表现差异。

**证据与限制：**各规格能力差异大，小模型在高难度基准（如 HLE、AIME）上得分明显偏低；音频仅限 E2B、E4B、12B 且最长 30 秒；基准结果为指令微调模型在特定数据集上的表现，不代表所有任务；报告自述的安全改进与性能数字为官方评测结果，训练数据的具体规模和构成未公开。

[原文](https://ai.google.dev/gemma/docs/core/model_card_4)
