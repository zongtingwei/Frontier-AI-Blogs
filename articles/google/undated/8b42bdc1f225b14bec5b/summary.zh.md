---
article_id: 8b42bdc1f225b14bec5b
source_content_hash: 2a3bc199d689ad054cf30fdbdd1c60b339c3bfda5c058064b8fe79902a612c52
generated_at: '2026-11-16T15:48:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2a3bc199d689ad054cf3
source_anchor: generates tokens using discrete diffusion. This open-weights model
  is multimodal
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:11+00:00'
  source_content_hash: 2a3bc199d689ad054cf30fdbdd1c60b339c3bfda5c058064b8fe79902a612c52
  reading_scope: full_text
---

# DiffusionGemma 26B A4B 模型卡：离散扩散多模态语言模型技术报告

该报告介绍 Google DeepMind 的开源权重模型 DiffusionGemma，基于 26B A4B MoE Gemma 4 架构，用离散扩散替代逐 token 自回归：编码器预填充 prompt 并生成 KV 缓存，解码器以双向注意力对 256 token 的'画布'并行去噪，画布完成后追加至缓存再生成下一块。模型总参数 25.2B、激活 3.8B（128 专家激活 8 个另加 1 共享）、30 层、上下文最长 256K、词表 262K，支持文本、图像（可变长宽比与分辨率）和视频帧输入。基准显示其速度优势明显：低批量 H100 FP8 下每正向传播生成 15-20 个 token，用户侧速度超 1100 token/秒，但多数评测低于对应 Gemma 4 26B A4B（如 MMLU Pro 77.6% 对 82.6%，AIME 2026 无工具 69.1% 对 88.3%），HLE 无工具除外（11.0% 对 8.7%）。报告还给出采样配置（最大去噪步数 48、熵界 0.1、自适应停止）、thinking 模式控制 token、多轮对话中不保留历史思考内容、图像置于文本之前、视觉 token 预算（70 至 1120）、视频最长 60 秒（1 帧/秒）等最佳实践。训练数据涵盖网页、代码、数学、图像，含 140+ 语言，截止 2025 年 1 月，并经 CSAM 与敏感数据过滤；安全评测称内容安全较前代 Gemma 有明显改进。

**阅读价值：**帮助开发者判断是否采用该模型：需要低延迟高吞吐本地推理时可参考其扩散解码机制与采样参数配置；文档给出 thinking 控制 token、多轮对话规则、视觉 token 预算和模态顺序等可直接照做的部署细节；基准表可用于与 Gemma 4 同规模模型做能力与速度权衡。

**证据与限制：**结果为 Google 自报评测，基于指令微调版与推荐的 Entropy Bound 采样器，速度数据限定 H100 FP8 低批量场景。多数基准低于 Gemma 4 26B A4B，报告未给出第三方复现。模型可能产生错误或过时信息、难以处理细微语义与常识推理，训练数据偏差会影响输出。视频处理按 1 帧/秒计最长 60 秒。

[原文](https://ai.google.dev/gemma/docs/diffusiongemma/model_card)
