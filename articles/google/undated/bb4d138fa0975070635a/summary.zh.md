---
article_id: bb4d138fa0975070635a
source_content_hash: d760b008ea6fa7e0ef84faaa50dacc71c048c13965dca748fbef42c5c91b0929
generated_at: '2026-11-16T15:47:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d760b008ea6fa7e0ef84
source_anchor: The VPN approaches the best possible performance on the Moving MNIST
  benchmark, a leap
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:40+00:00'
  source_content_hash: d760b008ea6fa7e0ef84faaa50dacc71c048c13965dca748fbef42c5c91b0929
  reading_scope: full_text
---

# Video Pixel Networks（VPN）视频像素生成模型技术报告

该报告由 Google DeepMind 团队提出 Video Pixel Network（VPN），一个对视频原始像素值离散联合分布建模的概率生成模型。VPN 按时间、空间和颜色三个维度对视频张量做四维依赖链分解，架构由分辨率保持的 CNN 编码器加 Convolutional LSTM 处理时间依赖，再由 PixelCNN 解码器用掩码卷积捕获空间和颜色依赖，对 256 级原始像素强度输出多项式分布；网络使用乘法单元（MU）、残差乘法块（RMB）和编码器中的膨胀卷积。在 Moving MNIST 基准上，VPN 取得 87.6 nats/frame，接近计算出的下界 86.3，显著优于此前最优的 179.8 和基线模型的 110.1；在 Robotic Pushing 基准上最优变体相对基线将负对数似然降低超过 65%（验证集 0.62 对 2.06 nats/dimension），且在含训练中未见新物体的测试集上结果相近，表明可泛化到新物体和新动作序列。基线模型只建模时间依赖，缺少空间和颜色依赖，会产生模糊或高频噪声等系统性伪影，说明四维依赖结构是避免这些伪影的关键。

**阅读价值：**适合研究视频生成与视频预测的读者了解逐像素自回归建模如何避免模糊伪影，以及四维依赖分解、分辨率保持网络、乘法单元与膨胀卷积等架构设计的具体作用；报告给出两个基准上的完整实现细节（块数、通道数、优化器、学习率、训练步数）和消融对比，可用于复现或与后续视频预测方法作定量参照。

**证据与限制：**结果限于两个相对受控的基准（64×64 的 Moving MNIST 与 Robotic Pushing），训练和生成成本高，报告称生成一秒 64×64 视频需约 10^5 次采样；Moving MNIST 上乘法单元相对 ReLU 无明显优势；报告为 2016 年的 arXiv 技术报告，数据集规模小，未涉及更高分辨率自然视频或下游任务表现。

[原文](https://arxiv.org/pdf/1610.00527)
