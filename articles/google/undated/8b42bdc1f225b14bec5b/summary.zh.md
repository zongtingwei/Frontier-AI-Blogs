---
article_id: 8b42bdc1f225b14bec5b
source_content_hash: b62578e42e1ac3eab6a6bb9bb252e42eba7ad2b4e207a939811a53c677dbadb1
generated_at: '2026-11-24T06:26:13+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b62578e42e1ac3eab6a6
source_anchor: Based on the 26B A4B Mixture-of-Experts (MoE) Gemma 4 architecture
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:26:13+00:00'
  source_content_hash: b62578e42e1ac3eab6a6bb9bb252e42eba7ad2b4e207a939811a53c677dbadb1
  reading_scope: full_text
---

# DiffusionGemma 模型卡：基于离散扩散的多模态开源模型

报告介绍 DiffusionGemma，这是 Google DeepMind 基于 26B A4B MoE Gemma 4 架构的生成模型，总参数 25.2B、激活 3.8B，采用编码器-解码器结构：编码器预填充并缓存提示上下文，解码器以双向注意力对 256 token 的画布并行去噪，实现块级自回归采样。模型支持文本、图像和视频输入（截至 2025 年 1 月数据、140+ 语言预训练、35+ 语言开箱即用），上下文最长 256K token，专家配置为 128 中激活 8 个加 1 个共享专家。基准测试显示多数指标低于同规模 Gemma 4 26B A4B（如 MMLU Pro 77.6% 对 82.6%，AIME 2026 69.1% 对 88.3%），但 HLE no tools 略高（11.0% 对 8.7%）。报告称在使用推荐 Entropy Bound 采样器、H100 FP8、低批量设置下每次前向生成 15-20 token，用户级速度可超过 1100 token/秒。报告还给出采样配置（最多 48 步去噪、熵界 0.1、自适应停止条件）、思考模式控制 token、多模态输入顺序和图像 token 预算（70-1120）等最佳实践。

**阅读价值：**帮助开发者了解扩散语言模型的架构差异（块级去噪 vs 逐 token 自回归）、具体推理配置和性能取舍，可用于评估是否适合低批量、高吞吐的本地或单加速卡部署，并按报告建议配置采样参数、思考模式和多模态输入顺序。

**证据与限制：**这是模型卡中的官方自报数据，基准对比针对指令微调版本且依赖特定采样配置；多数基准低于同规模 Gemma 4，速度数字基于 H100 FP8 低批量等特定条件，实际效果因硬件和任务而异。报告注明训练数据存在偏差与知识截止（2025 年 1 月），模型可能产生事实错误，安全评测为官方自报结果。

[原文](https://ai.google.dev/gemma/docs/diffusiongemma/model_card)
