---
article_id: 75637b3f737f439d3f33
source_content_hash: c3eecf7fb46a3f35d0f37f72a30f32e6663d593ed705c962114bc19128f0794c
generated_at: '2026-11-16T15:43:24+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c3eecf7fb46a3f35d0f3
source_anchor: for building segmentation we achieve 79.0% mIoU, compared to the high-resolution
  teacher model accuracy of 85.5% mIoU
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:23+00:00'
  source_content_hash: c3eecf7fb46a3f35d0f37f72a30f32e6663d593ed705c962114bc19128f0794c
  reading_scope: full_text
---

# 基于 Sentinel-2 的 50 cm 分辨率建筑与道路检测技术报告

这是 Google Research 的技术报告，介绍用多帧 10 m 分辨率 Sentinel-2 图像生成 50 cm 分辨率建筑和道路分割掩膜的方法。核心是教师-学生框架：先用 50 cm 高分辨率图像训练教师模型并自动标注约 1000 万训练样本，再用学生模型（HRNet 编码器加跨时间特征融合与均值融合解码器）仅凭 32 帧 Sentinel-2 图像堆栈端到端地复现教师输出。在非洲人工标注验证集上，建筑分割达 79.0% mIoU（教师为 85.5%），相当于单帧 4 m 分辨率图像模型的水平；基于质心预测的建筑计数 R² 为 0.912（MAE 5.67），建筑高度预测平均绝对误差 1.5 米（基于北美、欧洲、日本的 DSM/DTM 标签）。报告还给出输入/输出分辨率、时间帧数量、训练集规模的消融实验。

**阅读价值：**了解如何用免费的 Sentinel-2 时序图像替代昂贵的高分辨率卫星影像进行大范围建筑与道路制图的具体方法与架构细节；消融表格可直接指导类似多帧超分辨率分割项目的设计选择（如时间帧数、输入上采样、跨时间融合）；方法产出的建筑数据曾覆盖非洲、南亚东南亚和拉美并可公开获取，可用于城市化观测、灾害响应等场景。

**证据与限制：**学生模型性能仍低于教师模型（mIoU 差距约 3.3–6.5 个百分点），在小型建筑密集、树木遮挡、沙漠和高大建筑等场景下表现较差；方法依赖一次性获取较多高分辨率影像训练教师模型，且需要某地点能拼出 32 帧无云 Sentinel-2 堆栈，多云地区（如赤道几内亚）堆栈可能跨越两年以上；报告自述结果为初步结果，未评测变化检测任务；高度预测的评价使用教师标签排除非建筑像素，非人工标注。

[原文](https://arxiv.org/pdf/2310.11622)
