---
article_id: 4cdcb80ccc3c90f76980
source_content_hash: 816ca5b1402b6970ae79f9cf3230d1e9afc34f3ce3b41f367fe69e51a3f56b9c
generated_at: '2026-11-16T15:43:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 816ca5b1402b6970ae79
source_anchor: predicting cellular-resolution neural activity throughout an entire
  vertebrate brain
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:35+00:00'
  source_content_hash: 816ca5b1402b6970ae79f9cf3230d1e9afc34f3ce3b41f367fe69e51a3f56b9c
  reading_scope: full_text
---

# ZAPBench：斑马鱼全脑神经活动预测基准（ICLR 2025 论文）

该论文（发表于 ICLR 2025）提出 Zebrafish Activity Prediction Benchmark（ZAPBench），用于衡量在脊椎动物全脑范围内以单细胞分辨率预测未来神经活动的能力。数据来自一只 6 天受精后幼鱼在虚拟现实中接受九种视觉刺激条件（如 GAIN、FLASH、TAXIS 等）约两小时的光片钙成像，原始体积为 2048×1328×72×7879 体素（XYZT），经弹性对齐、基于 Flood Filling Networks 的体素级分割（人工标注约 2,000 个神经元作训练数据）后提取出 71,721 个神经元的 ΔF/F 活动轨迹。基准任务为给定短（4 步，约 4 秒）或长（256 步）上下文，预测后续 32 步（约 0.5 分钟）活动，以 MAE 评分，并提供均值与刺激诱发两个朴素基线；数据按条件分为 70%/10%/20% 训练/验证/测试，且完全保留 TAXIS 条件仅用于测试。报告评测了 Linear、TiDE、TSMixer、Time-Mix 等时间序列模型和基于 U-Net 的体积视频模型：模型总体优于朴素基线，但刺激基线在短上下文、32 步预测下仍具竞争力（120 次运行中仅 53 次超过它）；U-Net 在短上下文整体最好，长上下文下各模型差异很小；时间序列模型可能未充分利用跨神经元信息；误差在脑内呈聚集分布，背侧前部（pallium）MAE 较高。同一样本的突触分辨率 EM 体积正在重建与校对中，约 190,000 个疑似胞体，初步配准使约 45,000 个细胞获得匹配，未来可与活动数据结合。

**阅读价值：**提供公开的全脑活动数据、基准划分、评测代码和交互式 3D 可视化工具（google-research.github.io/zapbench），可用于开发和比较神经活动预测方法、时间序列与体积视频模型的多变量长序列评测，以及大规模钙成像后处理（弹性对齐、FFN 分割）流程的参考实现。

**证据与限制：**数据仅来自单一幼鱼标本，跨个体泛化性受限；钙成像是间接、低通滤波式的活动测量（约 1 Hz 体积采样，远低于峰电位频率），腹侧部分脑区未被成像；分割未经逐个校对，存在少量分裂/合并错误，且存在竖条纹结构噪声；MAE 指标有限，报告指出存在未知的不可约随机误差下限；基准行为仅覆盖视觉诱发的部分行为谱，模型结果不构成对脑功能机制的因果解释；EM 连接组在报告发表时仍在重建中，尚未整合进基准。

[原文](https://arxiv.org/pdf/2503.02618)
