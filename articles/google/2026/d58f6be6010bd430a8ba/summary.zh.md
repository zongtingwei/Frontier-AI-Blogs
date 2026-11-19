---
article_id: d58f6be6010bd430a8ba
source_content_hash: cc43932582a1f3b4c0c9eed2cb51cbc2d92ebbad5f97621f76bf7076ca90f566
generated_at: '2026-11-19T05:31:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cc43932582a1f3b4c0c9
source_anchor: a 744M-parameter general-purpose multimodal embedding model that maps
  text, images, video, and audio
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:31:37+00:00'
  source_content_hash: cc43932582a1f3b4c0c9eed2cb51cbc2d92ebbad5f97621f76bf7076ca90f566
  reading_scope: full_text
---

# EmbeddingGemma 2 技术报告：统一高效的多模态嵌入模型

报告介绍 EmbeddingGemma 2，一个 744M 参数的开源多模态嵌入模型，可将文本、图像、视频、音频及其任意交错组合映射到统一嵌入空间。其架构由 271M 双向 transformer 主干、167M 视觉编码器（ViT，patch size 16）和 305M 音频编码器（基于 USM 的 conformer，训练期间冻结）组成，模态编码器参数模块化，可按需加载为纯文本（271M）、视觉-语言（439M）或音频-语言（577M）模式。训练分三阶段：文本预微调（约 300B tokens）、多模态预微调（约 2T tokens）以蒸馏损失为主、多模态微调（约 600B tokens）转为对比损失并加入 spread-out 正则和 Matryoshka 表示学习（支持 768/512/256/128 维截断嵌入），最后做单轨迹检查点平均，并提供 int4 量化感知训练检查点。消融显示：去掉 PLE 专用查找表反而提升性能（MMEB-v2 Video +0.69、VisDoc +0.61）、微调阶段的对比学习优于继续蒸馏、训练视觉编码器明显优于冻结、视觉 token 预算对视觉文档任务敏感。评测覆盖 MTEB、MMEB-v2、MIEB(lite)、MAEB、MSEB 等七个基准，报告称在所有模态上建立新的 Pareto 前沿：MTEB(Code) Mean(Task) 78.7，MMEB-v2 总分 59.0（最小参数模型），MIEB(lite) 60.2，MSEB(Retrieval) 原生音频 69.54 显著高于 ASR 路线的 57.59。Q4_C 量化下 Pixel 11 Pro 推理峰值内存为文本 191MB、全模态 567MB。

**阅读价值：**为需要在资源受限或端侧环境部署多模态检索、分类、聚类和 RAG 的开发者提供参考：可选择量化检查点、截断嵌入维度、调节视觉 token 预算（70-1120）和按模态加载编码器以平衡质量与成本；消融结果（PLE 简化、视觉编码器共训、原生音频优于 ASR）可直接指导多模态嵌入模型训练方案设计；报告中各基准逐任务分数可用于选型对比。

**证据与限制：**所有质量结论来自报告自述的公开基准评测，对比时不同基准的参数门槛不同（如 MTEB 取 1B 以下、MMEB-v2 取 2B 以下），并排除了训练数据污染超 25% 的模型；消融实验使用中间配方，分数不代表最终模型；视频 token 预算超过 280 后性能可能下降，视觉文档任务仍可从更高预算获益；音频方面模型在部分零样本副语言学任务上表现差（如 VoxPopuliGenderClustering 仅 0.40）；报告未独立第三方复核，模型发布页面为博客当时信息。

[原文](https://arxiv.org/pdf/2610.37364)
