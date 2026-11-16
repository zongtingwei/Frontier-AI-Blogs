# Qwen-Drive-1.0：面向自动驾驶的视觉语言基础模型技术报告

[阿里 Qwen 报告目录](../../../../indexes/zh/qwen/reports.md) · [原始 PDF](files/b53c66b6797c053dc6238944ec38080acc9efd7ef9712395b85e083573fbc4aa.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2026-09-02

报告介绍 Qwen-Drive-1.0，一个以 Qwen3.5-4B 为共享骨干、不改预训练 VLM 架构的自动驾驶视觉语言基础模型，统一 3D 感知、驾驶 VQA 与运动规划。外挂 BEV 感知头联合执行 3D 检测、语义占据预测与 BEV 地图分割，作为共享表征的 3D 探针；Planning Expert（32 层扩散 transformer，约 1.1B 参数）缓存 VLM 的 key/value，用流匹配生成 5 秒 50 路点自车轨迹。训练分四阶段：感知头预训练、感知与 VQA 联合训练、规划专家预训练、基于任务级奖励的强化学习；数据侧统一 nuScenes 与 OpenScene 的检测/占据/地图标签空间（七类检测、十类占据、六类地图），对 5.53M 公开驾驶 VQA 数据改写并过滤至 3.09M，构建 Planning 推理（Chain-of-Causation）等自建数据。结果：nuScenes 3D 检测 43.95 mAP、地图 60.99 mIoU，OpenScene 43.45 mAP、71.27 map mIoU；驾驶 VQA 平均 69.43（较 Qwen3.5-4B 提升 5.91），PAI-AV-CoC 整体准确率 41.26 远超对比模型；WOD-E2E 测试集 RFS 7.91，NAVSIM PDMS 90.7（RL 后）；AlpaSim 闭环中 RL 将 off-road 率从 24.0% 降至 12.0%，at-fault 接近事件率 11.0%。通用视觉语言能力基本保留（知识类基准平均 66.41 vs 67.40）。报告同时指出模型在多时间尺度因果归因、推理与轨迹一致性上仍不稳定，OpenScene 机生成的占据标签含浮空体素等噪声，混合训练导致 nuScenes 占据 mIoU 相比仅用 nuScenes 训练下降 26.6%。

### 用途

可用于了解如何在预训练 VLM 上外挂显式 3D 感知与轨迹生成模块而不损失通用能力，为构建统一驾驶基础模型提供架构（BEV 探针、流匹配规划头）、四阶段训练流程、跨数据集标签统一方案和强化学习奖励设计的具体参考；报告的负结果（占据标签噪声、跨源负迁移、推理与轨迹不一致）对同类工作有警示作用。

### 证据与限制

所有结果来自公开基准与模拟器（nuScenes、OpenScene、NAVSIM、WOD-E2E、PAI-AV、AlpaSim），无真实道路部署验证；WOD-E2E 验证集 RFS 8.45 超过人类 8.13 属于奖励训练内优化而非泛化；NAVSIM 为非反应式伪闭环，PDMS 不能直接代表交互式驾驶质量；PAI-AV 标准集与训练数据官方重叠，需参考其 700 帧无泄漏子集（3 秒平均 ADE 0.42 m）；纯视觉方案与基于视觉的专用检测器对比时输入分辨率和日程受控，但未与激光雷达方法比较；CAUSAL 推理基准 PAI-AV-CoC 由 Qwen 系模型作裁判并基于自建数据，存在评测协议相关性；报告自述规划推理对因果结构和轨迹一致性仍不可靠。

[原文](https://arxiv.org/pdf/2609.00111)
