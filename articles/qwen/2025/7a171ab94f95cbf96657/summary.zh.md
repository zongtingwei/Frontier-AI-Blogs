---
article_id: 7a171ab94f95cbf96657
source_content_hash: 9f5a8e6cca580cbfe7edcfd2a86fbaebcd0b9a7138f52377dd290826d1da8c81
generated_at: '2026-12-11T03:19:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9f5a8e6cca580cbfe7ed
source_anchor: we introduce windowed attention in most layers, which ensures that
  computational cost scales
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:19:05+00:00'
  source_content_hash: 9f5a8e6cca580cbfe7edcfd2a86fbaebcd0b9a7138f52377dd290826d1da8c81
  reading_scope: full_text
---

# Qwen2.5-VL 技术报告：视觉语言模型架构、训练与评测

报告介绍 Qwen2.5-VL 系列视觉语言模型（含 3B、7B、72B 三个规格），架构由重新设计的 ViT 视觉编码器、MLP 视觉语言合并模块和 Qwen2.5 LLM 组成。关键技术包括：视觉编码器采用窗口注意力（仅四层全注意力，窗口最大 112×112）降低计算开销并支持原生动态分辨率；将 MRoPE 时间维与绝对时间对齐，配合动态 FPS 采样实现长视频理解与秒级事件定位；用输入图像实际尺寸表示边界框坐标，支持框定位、点定位与计数。预训练语料从 1.2 万亿 token 扩展到约 4.1 万亿，分三阶段（ViT 对齐、多模态预训练、长上下文预训练，序列长度 8192 至 32768）；后训练采用 SFT 加 DPO，SFT 数据约 200 万条（纯文本与多模态各半），并使用领域分类过滤、基于奖励模型的筛选和拒绝采样提升推理数据质量。评测方面，72B 在 MMMU 得 70.2、MathVista 74.8、DocVQA 96.4、OCRBench_v2 英文 61.5/中文 63.7；Charades-STA 视频 grounding mIoU 50.9；GUI Agent 上 ScreenSpot 准确率 87.1%、ScreenSpot Pro 43.6%，AndroidWorld 成功率 35%（不借助辅助标记）。报告称 72B 在文档与图表理解上可比肩 GPT-4o 与 Claude 3.5 Sonnet。

**阅读价值：**可用于了解开源视觉语言模型的技术实现细节：原生动态分辨率与绝对时间编码的设计动机、窗口注意力降低视觉编码器计算量的方式、文档解析的 QwenVL HTML 格式、三阶段预训练与 SFT/DPO 训练流程，以及 SFT 数据过滤与拒绝采样的具体做法；报告中各基准的详细得分可用于同类模型横向对比。

**证据与限制：**各项结果为阿里 Qwen 团队自报的基准测试分数，对比模型的版本与时点以报告为准；评测视频最多 768 帧、视频 token 上限 24576；在线 Agent 评测依赖特定平台环境；报告未提供第三方复现验证，模型能力描述为官方结果而非独立评测。

[原文](https://arxiv.org/pdf/2502.13923)
