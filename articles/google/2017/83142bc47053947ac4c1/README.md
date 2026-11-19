# Parallel Multiscale Autoregressive Density Estimation 技术报告：并行多尺度自回归密度估计

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/26d17587fa382262cc26416f4768f7752045b76f489d17d9f5ce1307fd6c8e5e.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2017-03-10

报告提出 Parallel Multiscale PixelCNN，一种并行化的 PixelCNN。其核心做法是把图像以 2×2 块分块，按四个角点组成像素组，在组间保持自回归结构、组内像素在给定低分辨率图像和上下文条件下建模为条件独立；通过由粗到细的多尺度上采样网络（ResNet 编码加可选的浅层 PixelCNN，分 type-A 与 type-B 两种），采样复杂度从原 PixelCNN 的 O(N) 降到 O(log N)，视频条件下的 O(T) 版本每帧只需常数次网络评估。评测覆盖 ImageNet 类条件生成（32/64/128 分辨率负对数似然分别为 3.95/3.70/3.55 bits per sub-pixel）、CUB/MPII/MS-COCO 的文本与结构条件生成（如 CUB 上 2.98 对 PixelCNN 的 2.92）、Robot Pushing 动作条件视频生成，以及从 8×8 到 512×512 的超分辨率。速度上，32×32 图像采样相比 O(N) PixelCNN 达约 100×加速，64×64 视频的 O(T) VPN 达约 5000×加速。

### 用途

可用于理解如何通过切断弱像素依赖与多尺度分组来并行化自回归图像模型的采样，为设计高分辨率快速生成模型、条件图像合成（文本、关键点、分割）和视频预测提供架构参考；报告中的似然对比表和采样时间表可用于快速生成类密度模型的性能基线比较。

### 证据与限制

报告为 2017 年 DeepMind 技术报告，基于当时硬件（Nvidia Quadro M4000）和实现的数值，不反映后续技术或当前可用性。多尺度模型的似然略逊于原始 PixelCNN（如 CUB 2.98 vs 2.92，MS-COCO 3.16 vs 3.08）；O(T log N) VPN 模型在测试集上因对训练臂与相机配置过拟合出现性能下降；ImageNet 模型样本质量受单网络对 1000 类容量分配限制；似然数字依赖像素量化与分辨率设置，不同实现间可比性有限。

[原文](https://arxiv.org/pdf/1703.03664)
