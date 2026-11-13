---
article_id: 761e685eac3e57a5db36
source_content_hash: 241c8f4f952282fcce5f8fac40fa57f645f4f81ee5c631f3eb8a5de62addbd49
generated_at: '2026-11-13T15:42:23+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 241c8f4f952282fcce5f
source_anchor: We do not perform any CLIP reranking or cherry-picking for GLIDE.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:42:22+00:00'
  source_content_hash: 241c8f4f952282fcce5f8fac40fa57f645f4f81ee5c631f3eb8a5de62addbd49
---

# GLIDE：文本引导扩散模型的写实图像生成与编辑

报告研究文本条件扩散生成与局部图像编辑，采用35亿参数基础模型生成64×64图像，再由15亿参数上采样模型提升至256×256；比较噪声感知CLIP引导与无分类器引导，后者通过微调时随机置空20%的文本条件学习无条件预测，并通过额外输入保留区域与掩码微调图像补全能力。报告结合自动指标和人工成对比较发现，无分类器引导的写实度与文本匹配度更受评审偏好，而CLIP分数呈相反趋势；在DALL-E以0.85温度生成并从256张候选中重排选优的比较中，未经重排的GLIDE在两项人工评价中的胜率分别为87%和69%，其MS-COCO零样本FID为12.24，移除与训练集相似的验证图像后为12.89。编辑示例展示了与环境光照、阴影和风格协调的补全，但复杂异常概念仍会失败；报告当时仅发布经数据过滤训练的3亿参数模型及相关组件，红队测试仍发现偏见与模型组合带来的防护局限。

**阅读价值：**可作为比较扩散引导策略、设计文本条件补全模型及组织人工与自动评测的研究参考；CLIP分数与人工判断不一致的结果，有助于审查单一相似度指标能否代表生成质量。

**证据与限制：**主要量化证据来自MS-COCO提示及指定采样设置，FID最优引导尺度与人工评价采用的尺度不同，图像裁剪方式也与部分既有工作不同。编辑结果主要为示例，部分补全会忽略文本；未优化模型在单张A100上生成一图约需15秒。公开过滤版不等同于完整模型，有限红队测试与训练图像复现检查不能证明风险已消除。

[原文](https://arxiv.org/pdf/2112.10741)
