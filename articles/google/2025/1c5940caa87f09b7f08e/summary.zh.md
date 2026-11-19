---
article_id: 1c5940caa87f09b7f08e
source_content_hash: 290cad86c659e0ee8d43aa0053cdc90908fd5bcd432d282d35b3723cd987ec9b
generated_at: '2026-11-19T05:31:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 290cad86c659e0ee8d43
source_anchor: a unified transformer architecture to jointly infer depth, spatio-temporal
  correspondence, and full camera parameters
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:31:36+00:00'
  source_content_hash: 290cad86c659e0ee8d43aa0053cdc90908fd5bcd432d282d35b3723cd987ec9b
  reading_scope: full_text
---

# D4RT技术报告：基于查询机制的统一动态4D场景重建与跟踪

报告介绍Google DeepMind提出的D4RT，一个前馈模型，用统一transformer架构从单个视频联合推断深度、时空对应关系和完整相机参数。其核心是查询式解码机制：编码器将视频压缩为Global Scene Representation，轻量级解码器通过查询(2D坐标、源时刻、目标时刻、相机参考时刻)独立预测任意点的3D位置，避免密集逐帧解码和多任务专用解码器。该接口可统一实现点轨迹、点云、深度图、内外参等任务，并借助占用栅格算法实现全像素稠密跟踪（自适应加速5–15倍）。模型采用ViT-g编码器（约10亿参数）加8层交叉注意力解码器，在48帧256×256片段上用64块TPU训练2天多。评测显示其3D跟踪速度比此前方法快18–300倍，姿态估计达200+ FPS（比VGGT快9倍、比MegaSaM快100倍），在TAPVid-3D、Sintel、ScanNet、KITTI、Bonn等基准的深度、点云和相机姿态任务上均达到当时最优水平。消融实验确认局部RGB patch嵌入、辅助损失、预训练VideoMAE初始化和骨干规模均显著影响性能。

**阅读价值：**可了解如何用单一查询式解码接口统一深度估计、点跟踪、点云重建和相机标定等多种4D任务；其中基于占用栅格的稠密跟踪算法、独立查询解码的设计取舍（训练效率、并行推理、避免查询间自注意力导致的性能下降）以及局部RGB patch提升细节保真度的做法，对设计可扩展的几何感知模型有直接参考价值；附录中的长视频分段对齐和高分辨率亚像素解码方案也可复用。

**证据与限制：**报告结论基于其自报的评测设置：训练与部分评测数据包含内部数据集；长视频结果是在无环检测和全局优化的分段拼接下测得；速度对比时对基线做了移除无关解码头的有利调整；多任务对齐依赖尺度/尺度平移或Sim(3)对齐，指标反映相对精度而非绝对度量重建；相机模型假设针孔模型，畸变模型需额外非线性优化步骤。报告未涉及下游应用验证，模型参数量大（ViT-g约1B），实际部署成本未讨论。

[原文](https://arxiv.org/pdf/2512.08924)
