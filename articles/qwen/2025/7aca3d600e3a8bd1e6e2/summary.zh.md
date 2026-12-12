---
article_id: 7aca3d600e3a8bd1e6e2
source_content_hash: f4c47740cbe5c3e3939bb7af90e539d34e38101e33034948610380f9b1453be7
generated_at: '2026-12-11T03:19:04+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f4c47740cbe5c3e3939b
source_anchor: achieves state-of-the-art performance, demonstrating its strong capabilities
  in both image generation and editing
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:19:04+00:00'
  source_content_hash: f4c47740cbe5c3e3939bb7af90e539d34e38101e33034948610380f9b1453be7
  reading_scope: full_text
---

# Qwen-Image 技术报告：图像生成基础模型

该报告介绍 Qwen-Image，一个约 20B MMDiT 参数的图像生成基础模型，架构由三部分组成：Qwen2.5-VL 作为条件编码器、单编码器双解码器 VAE（图像解码器基于 Wan-2.1-VAE 微调，仅训图像解码器）以及双流 MMDiT 扩散主干，并提出多模态可扩展位置编码 MSRoPE，将文本视为沿图像对角线拼接的二维位置。数据方面构建了数十亿图文对、按 Nature（约55%）、Design（约27%）、People（约13%）、合成数据（约5%）分类，经七阶段渐进过滤（清晰度、图文对齐、文字渲染增强、高分辨率精修等），并通过纯渲染、场景合成、结构化模板三种策略合成文字渲染数据。训练采用 flow matching 目标与课程式策略（分辨率从 256p 经 640p 到 1328p，从非文本到文本、从粗到精数据），基于 Megatron 的 Producer-Consumer 分布式框架（实测关闭激活检查点使每迭代时间从 7.5s 降至 2s，显存从 63GB 增至 71GB），后训练包括 SFT、DPO 和 GRPO。图像编辑通过双编码机制（Qwen2.5-VL 提供语义特征、VAE 提供重建特征）并扩展 MSRoPE 增加帧维度。评测上，模型在 GenEval 达 0.87（RL 后 0.91）、DPG 达 88.32，自建中文渲染基准 ChineseWord 总体准确率 58.30（对比 GPT Image 1 [High] 的 36.14、Seedream 3.0 的 33.05），LongText-Bench 中文 0.946；编辑任务在 GEdit-Bench 中英均为最高分（7.56/7.52），ImgEdit 总分 4.27；GSO 新视角合成 PSNR 15.11，深度估计在五个数据集上接近专用模型但未超越。在自建 AI Arena 人类评测中排第三，落后 Imagen 4 Ultra Preview 0606 约 30 Elo。

**阅读价值：**适合图像生成与编辑模型的研究者了解大规模训练工程细节：七阶段数据过滤管线、文字渲染数据合成策略、MSRoPE 位置编码设计、DPO/GRPO 用于 flow matching 的公式化，以及 Producer-Consumer 分布式训练的具体取舍（如激活检查点的显存与速度权衡）。报告还给出了 ChineseWord 中文渲染基准的构建方法，可用于评测复现。

**证据与限制：**评测分数多来自自建基准（ChineseWord、AI Arena）或由 GPT-4.1 评分的基准，AI Arena 对比中排除了含中文文字的提示；深度估计结果基于 DepthPro 教师监督的独立 SFT，未超越专用判别模型；新视角合成与深度估计仅为生成式框架在传统任务上的探索；训练数据规模、算力预算与具体超参数未完整披露；所有结果为报告发布时（2025 年 8 月）的自报评测。

[原文](https://arxiv.org/pdf/2508.02324)
