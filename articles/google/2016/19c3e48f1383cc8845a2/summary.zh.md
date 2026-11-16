---
article_id: 19c3e48f1383cc8845a2
source_content_hash: cf1db609e83a62f48f458f51b092a20c50501fc941a7b8b3fb534419ebe0bb30
generated_at: '2026-11-16T15:46:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cf1db609e83a62f48f45
source_anchor: we use two stacks of CNNs to deal with “blind spots” in the receptive
  field
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:46:56+00:00'
  source_content_hash: cf1db609e83a62f48f458f51b092a20c50501fc941a7b8b3fb534419ebe0bb30
  reading_scope: full_text
---

# Gated PixelCNN：门控卷积自回归条件图像生成报告

报告提出基于 PixelCNN 的条件图像生成模型 Gated PixelCNN。方法上，将原 PixelCNN 的卷积层间 ReLU 替换为门控激活单元 y = tanh(Wk,f ∗ x) · σ(Wk,g ∗ x)，并用水平堆栈（当前行）与垂直堆栈（上方各行）的双卷积结构消除掩码卷积造成的感受野盲点；条件版本在每层激活中加入潜在向量 h 的偏置项 p(x|h)，h 可为类别 one-hot 编码或卷积网络生成的人脸嵌入。训练在 32 GPUs 上以总 batch size 128 做了 200K 次同步更新，ImageNet 模型为 20 层、每层 384 隐藏单元、5×5 滤波器。关键结果：CIFAR-10 测试 NLL 为 3.03 bits/dim（PixelCNN 3.14，PixelRNN 3.00）；ImageNet 32x32 达 3.83、64x64 达 3.57，均优于 PixelRNN，且训练时间不到 PixelRNN 的一半（60 小时/32 GPUs）。应用实验包括：ImageNet 类别条件生成多样且类别区分明显的图像；用 triplet loss 训练的人脸嵌入条件生成同一未见人物在 不同姿态、光照下的新肖像；将 Conditional PixelCNN 作为自编码器解码器端到端训练，其 10/100 维瓶颈表征与 MSE 卷积自编码器相比产生多样而非逐像素复现的重构。报告还指出类别条件对 log-likelihood 提升不大，但显著改善样本视觉质量。

**阅读价值：**了解自回归图像生成中门控激活、双堆栈消除盲点等架构设计及其对 likelihood 与训练效率的影响；报告给出了 CIFAR-10 与 ImageNet 上的具体 bits/dim 对比数据、训练配置细节，以及类条件生成、人脸嵌入条件生成、PixelCNN 自编码器三类条件建模的实验设置与示例，可作为条件生成模型与图像先验设计的方法参考。

**证据与限制：**结果为 2016 年报告的模型在 CIFAR-10 与 32x32/64x64 ImageNet 上的 log-likelihood 与样本视觉效果，属当时报告数据；类别条件对 NLL 改善有限；人脸生成实验基于 Flickr 自动裁剪、质量参差的肖像数据，嵌入条件生成结果以报告展示的样本图为准；类别条件、人脸重建效果均为模型自报的生成样本，未做独立的下游评测；报告中 VAE 解码器结合、图像描述生成等仅为作者提出 future work。

[原文](https://arxiv.org/pdf/1606.05328)
