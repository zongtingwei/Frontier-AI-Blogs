---
article_id: 037740aca2c3ab83f801
source_content_hash: 0776dbf6fc2f0b461f203c3a29cc2865d248ffbe5227e44d8c7e2634290d5fe0
generated_at: '2026-11-13T15:08:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0776dbf6fc2f0b461f20
source_anchor: 'we propose a two-stage model: a prior that generates a CLIP image
  embedding given a text caption'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:42+00:00'
  source_content_hash: 0776dbf6fc2f0b461f203c3a29cc2865d248ffbe5227e44d8c7e2634290d5fe0
---

# unCLIP：基于 CLIP 潜表示的层级式文本条件图像生成技术报告

报告提出 unCLIP 两阶段文生图方法：先由 prior 模型（自回归 AR 或扩散模型）根据文本生成 CLIP 图像嵌入 z_i，再由扩散解码器以该嵌入（可选加上文本）为条件生成图像，训练时冻结 CLIP。解码器为 35 亿参数的 GLIDE 架构扩散模型，配两个上采样扩散模型将 64×64 逐步升到 256×256 和 1024×1024；prior 训练中 AR 版先对 CLIP 嵌入做 PCA 保留 319/1024 个主成分再量化预测，扩散版直接对连续向量建模。评测显示扩散 prior 一致优于 AR prior；在 MS-COCO 零样本 FID 上取得 10.39（AR prior 为 10.63），优于 GLIDE 的 12.24；人类评测中 unCLIP 在多样性上显著优于 GLIDE，真实感差距很小（扩散 prior 48.9%±3.1% 胜出率）。该方法还支持图像变体生成、嵌入插值、文本差向量驱动的零样本图像编辑，并可用于探测 CLIP 潜空间（如 typographic attack 下解码器仍生成苹果而非 iPod）。报告还训练了面向产品的版本，含 inpainting 等改动并经审美与安全过滤的数据训练。

**阅读价值：**了解 unCLIP 方法的完整技术细节、模型规模与训练超参数，可用于对比文生图架构的多样性-保真度权衡、复现 prior/解码器设计，或借助图像变体与 PCA 重建分析 CLIP 潜空间结构。

**证据与限制：**结果基于 OpenAI 自有约 250M（生成栈）与约 650M（CLIP 训练）图像数据集，未在 MS-COCO 训练集上直接训练；人类评测样本量 n=1000、误差为 95% 置信区间；报告自述 unCLIP 在属性绑定、连贯文字渲染和复杂场景细节上弱于 GLIDE，且提高基础分辨率会增加计算成本；产品版模型经过额外过滤与安全改动，与论文版设置不同。

[原文](https://arxiv.org/pdf/2204.06125)
