---
article_id: 6ffacd1de440ff9af1ae
source_content_hash: a4a9248206500a9274e0d24e63fa02bf854615d14ef08f860c8986eb98c4cc69
generated_at: '2026-11-16T15:44:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a4a9248206500a9274e0
source_anchor: a single Flamingo model can achieve a new state of the art for few-shot
  learning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:51+00:00'
  source_content_hash: a4a9248206500a9274e0d24e63fa02bf854615d14ef08f860c8986eb98c4cc69
  reading_scope: full_text
---

# Flamingo 视觉语言模型技术报告：基于少样本上下文学习的图像与视频理解

报告介绍 DeepMind 于 2022 年 4 月提出的 Flamingo 视觉语言模型（VLM）系列，它能接收任意交错的图像/视频与文本序列并生成自由文本。架构上，报告将冻结的对比式预训练 NFNet-F6 视觉编码器（经 Perceiver Resampler 压缩为 64 个视觉 token）与冻结的语言模型相连，在新插入的 gated xattn-dense 交叉注意力层上训练，并用 0 初始化的 tanh 门控保持初始化时语言模型输出不变。最大模型 Flamingo-80B 基于 70B Chinchilla 冻结语言模型，共 80B 参数，在 1536 块 TPUv4 上训练 15 天；训练数据为 M3W（约 4300 万网页的交错图文）、ALIGN（18 亿图文对）、LTIP（3.12 亿图文对）和 VTP（2700 万视频文本对）的加权混合，仅使用网络抓取的未标注数据。评测覆盖 16 个图像/视频-语言基准：报告称单个 Flamingo 模型仅用最多 32 个任务示例的少样本提示即在全部 16 项上大幅超越此前零样本/少样本方法，并在 6 项上超过使用约千倍任务数据的微调最优模型（如 VQAv2 67.6%、OKVQA 57.8%、COCO CIDEr 113.8@32 shots）；微调后在 VQAv2、VATEX、VizWiz、MSRVTTQA 和 HatefulMemes 五项上再创新纪录。消融实验表明交错图文数据对少样本能力至关重要（去除 M3W 使总评分从 68.4 降至 46.9），冻结预训练组件可避免灾难性遗忘。报告同时指出局限：分类任务落后于对比式模型、继承语言模型幻觉与偏差风险、上下文长度限制影响 VisDial 等 32-shot 评测，且模型仅用于研究、未公开。

**阅读价值：**适合了解冻结大语言模型与视觉编码器融合的早期代表性方案：gated xattn-dense 层、Perceiver Resampler、多模态网页数据（M3W）构建与梯度累积训练策略的具体设计均有详细描述，可用于复现思路或设计多模态少样本训练流程；消融表格对判断交错数据、门控、冻结策略等组件贡献有直接参考意义；报告的风险讨论（偏见、幻觉、毒性初步评估）也可作为多模态模型安全评估的参考框架。

**证据与限制：**结果为报告自报的 2022 年评测，基准为静态测试集且含 dev 基准曾用于设计决策（报告另设 11 个 held-out 基准估计无偏少样本表现）；分类任务（ImageNet 约 76-77% top-1）仍落后于对比式模型及其自身视觉编码器的零样本性能；少样本性能在超过 32 shots 后迅速饱和，长序列提示超出训练长度会显著降低性能；偏见与毒性评估是基于 Zhao et al. (2021) 提供的 COCO 性别/肤色划分的初步结果，未拒绝零假设不等于无差异；模型未公开，数字与能力不能外推到后续版本或其他实现。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/tackling-multiple-tasks-with-a-single-visual-language-model/flamingo.pdf)
