---
article_id: b57eb5cf39732f43fa01
source_content_hash: 722cb6034f501fba9b01b954b6d42bfb46e11b467cff2a3b4f87af4da5a14163
generated_at: '2026-12-11T03:19:19+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 722cb6034f501fba9b01
source_anchor: WorldMirror achieves state-of-the-art performance across diverse benchmarks
  from camera, point map, depth, and surface normal estimation to novel view synthesis
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:19:18+00:00'
  source_content_hash: 722cb6034f501fba9b01b954b6d42bfb46e11b467cff2a3b4f87af4da5a14163
  reading_scope: full_text
---

# HunyuanWorld-Mirror 技术报告：统一前馈3D重建模型 WorldMirror

报告介绍腾讯混元 WorldMirror（HunyuanWorld 1.1 核心），一个统一前馈3D重建模型：输入多视图图像及可选先验（相机位姿、标定内参、深度图），单次前向推理同时输出点云/point map、相机参数、多视图深度、表面法线和3D高斯（3DGS）。方法上提出多模态先验提示机制（位姿与内参编码为单token并拼接，深度以卷积token与视觉token相加），配合动态先验注入（训练时以0.5概率随机开关各先验）和涵盖任务排序、数据调度、渐进分辨率的课程学习策略。评测显示无先验时点图重建在7-Scenes与DTU平均精度较VGGT和π³分别提升10.4%与17.8%，全部先验组合下7-Scenes精度再提升58.1%；相机位姿估计在RealEstate10K与TUM-dynamics上达到领先零样本表现；法线估计（ScanNet/NYUv2/iBims-1）优于DSine、StableNormal等；新视角合成大幅超过AnySplat（RealEstate10K双视图PSNR 20.62 vs 17.62），训练使用15个数据集与32块H20 GPU，分两阶段共150 epoch。

**阅读价值：**可了解如何在一个前馈transformer中融合可选几何先验并统一多种3D预测任务，其中的单token先验嵌入、动态先验注入、法线混合监督（真值+深度平面拟合伪标签）与3DGS梯度一致性损失等设计可直接参考；模型权重和代码当时在 HuggingFace 与 GitHub 公开，可用于视频/多视图到3D的场景重建、新视角合成及基于预测法线的Poisson表面重建。

**证据与限制：**结果为报告自报的基准评测，Sintel动态场景、KITTI城市驾驶等动态或自动驾驶场景表现欠佳，作者归因于训练分布中此类数据不足；输入分辨率限于300至700像素，输入视图达数千时在消费级GPU上受限；报告未提供用户独立复现评测。

[原文](https://3d-models.hunyuan.tencent.com/world/worldMirror1_0/HYWorld_Mirror_Tech_Report.pdf)
