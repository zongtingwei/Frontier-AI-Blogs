---
article_id: f068c7cd563b03fe9177
source_content_hash: 1cea3682d87a9b8d767f753ed4113c704287ac0e6a63be2e1d0c5eb16f986aba
generated_at: '2026-12-16T04:23:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1cea3682d87a9b8d767f
source_anchor: 'Video Depth Anything: Consistent Depth Estimation for Super-Long Videos'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:28+00:00'
  source_content_hash: 1cea3682d87a9b8d767f753ed4113c704287ac0e6a63be2e1d0c5eb16f986aba
  reading_scope: full_text
---

# Video Depth Anything：面向超长视频的时间一致深度估计技术报告

报告提出 Video Depth Anything（VDA），基于 Depth Anything V2 构建，冻结其编码器，用新增的时空头（STH，在 DPT 头中插入若干时间自注意力层）替代原 DPT 头，并以时间梯度匹配损失（TGM）与 scale-shift-invariant 损失联合训练，无需光流或相机位姿等几何先验。训练数据为约 73 万带深度标注的视频帧（含 TartanAir、VKITTI、PointOdyssey、IRS 等合成数据及双目标注数据）和 62 万无标注图像的自蒸馏。推理采用关键帧引用加重叠插值的分段策略以避免长视频尺度漂移。在 KITTI、Scannet、Bonn、NYUv2 等零样本视频深度基准上，VDA-L 在几何精度（δ1）上于四个数据集取得 SOTA，时间一致性（TAE）优于全部对比方法，在 KITTI、Scannet、Bonn 上 δ1 领先约 10%；A100 上 VDA-L 单帧延迟 67ms，VDA-S 仅 9.1ms（约 30 FPS 可实时）。模型可处理数分钟（如 4690 帧）长视频，短帧合成数据集 Sintel 上精度不及 DepthCrafter。

**阅读价值：**可用于理解如何在图像深度基础模型上低成本加入时间一致性：冻结编码器加时空头、TGM 损失替代光流约束、关键帧引用抑制长视频尺度漂移的完整设计与消融数据；对机器人、AR/VR、视频编辑等需要时序稳定深度或点云生成、3D 视频转换的场景提供高效实现参考，小模型可实时推理。

**证据与限制：**深度为仿射不变的相对深度（整段视频共享 scale-shift），非绝对度量深度；训练主要依赖公开视频深度数据集，数量有限，骨干未解冻微调；Sintel 短序列上精度低于 DepthCrafter，作者归因于训练数据缺少电影类焦距数据；尚不支持流式视频处理；评测视频最长 500 帧，更长视频的一致性主要靠定性演示支持。

[原文](https://arxiv.org/pdf/2501.12375)
