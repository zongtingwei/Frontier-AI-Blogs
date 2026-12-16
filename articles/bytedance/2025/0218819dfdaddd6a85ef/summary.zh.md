---
article_id: 0218819dfdaddd6a85ef
source_content_hash: b60cb6445a7752ddc2ea0ffb2d0dd3dbd74ff262437a169ed55864a9b62cae11
generated_at: '2026-12-16T04:23:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b60cb6445a7752ddc2ea
source_anchor: Yuqing Wang1 Shuhuai Ren3 Zhijie Lin2† Yujin Han1
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:47+00:00'
  source_content_hash: b60cb6445a7752ddc2ea0ffb2d0dd3dbd74ff262437a169ed55864a9b62cae11
  reading_scope: full_text
---

# PAR：并行化自回归视觉生成技术报告

报告提出PAR，一种在标准自回归视觉生成模型中实现并行生成的简单方法，无需修改架构或tokenizer。核心观察是并行生成取决于token依赖强度：空间上相近的强依赖token难以并行（独立采样会导致局部结构畸变），而远距离区域的弱依赖token可并行生成。方法分两阶段：先顺序生成各区域的初始token以建立全局结构，再按对应位置跨区域并行预测其余token，配合组内双向注意力与组间因果注意力，并用2D RoPE保留空间位置信息，通过少量可学习token过渡到并行模式。评测上，图像生成在ImageNet 256×256训练343M至3.1B模型（VQGAN tokenizer，300 epochs）；相较基线LlamaGen-3B，PAR-4×生成步骤从576降至147、推理时间从12.41s降至3.46s（FID 2.29 vs 2.18），PAR-16×进一步加速9.5倍至1.31s（FID 2.88，约0.7 FID退化）。视频生成在UCF-101用MAGVIT-v2 tokenizer（64K词表重实现），PAR-16×实现12.6倍加速（3.44s vs 43.30s），FVD 103.4 vs 94.1。消融验证了初始顺序生成（FID 3.67→2.61）、组内全注意力（3.64→2.61）与远距离排序（光栅扫描并行FID 5.64 vs 本文2.61）的必要性；模型规模增大可缓解并行带来的质量损失。补充材料还给出与PyTorch compile等工程优化的叠加效果（PAR-3B-16×加compile达0.43s）及基于条件熵的token依赖分析。

**阅读价值：**适合研究视觉自回归模型推理加速的读者：报告给出可直接套用于标准AR transformer的重排序与注意力设计、ImageNet/UCF-101上不同模型规模的完整FID/FVD与延迟数据，以及并行度n、token排序、注意力模式等消融结论，可用于设计或复现多token并行生成方案，也可与vLLM/compile等工程优化叠加。

**证据与限制：**结果基于ImageNet 256×256类条件图像生成与UCF-101 128×128、17帧类条件视频生成，训练与评测设置以报告为准；速度测试为单张A100、batch size 1。FID/FVD为统计指标，不一定完全反映视觉质量；时间维度的视频并行生成探索效果不佳，留作未来工作；条件熵分析依赖高斯上界近似估计，仅为趋势性验证。

[原文](https://arxiv.org/pdf/2412.15119)
