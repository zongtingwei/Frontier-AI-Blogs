---
article_id: c3b6e210e9fc47330a5d
source_content_hash: 7ca3f84acc8e34573bb853d51be2b66ce9dd5e738e392371bb3cab4bf2b8a40e
generated_at: '2026-12-16T04:06:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7ca3f84acc8e34573bb8
source_anchor: We train the GR-3 model on a mixture of data sources, including robot
  trajectory data for imitation learning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:06:31+00:00'
  source_content_hash: 7ca3f84acc8e34573bb853d51be2b66ce9dd5e738e392371bb3cab4bf2b8a40e
  reading_scope: full_text
---

# GR-3 技术报告：面向双臂移动机器人的视觉-语言-动作模型

报告介绍 ByteDance Seed 开发的视觉-语言-动作（VLA）模型 GR-3，参数量 4B，采用 mixture-of-transformers 架构，基于 Qwen2.5-VL-3B-Instruct，用动作 DiT 以 flow matching 预测动作块。训练配方包括：机器人轨迹模仿学习（含任务状态辅助监督，强制动作模块关注语言指令）、与网络规模视觉-语言数据的协同训练、以及用 VR 设备采集的少量人类轨迹微调（约 450 条/小时，快于遥操作约 250 条/小时）。配套硬件为 22 自由度双臂移动机器人 ByteMini，采用 QDD 关节执行器和球形腕关节设计。真实世界实验覆盖三项任务：可泛化抓放任务中，GR-3 在未见指令和未见物体上的成功率分别达 77.1% 和 57.8%，优于基线 π0 的 40%；每物体仅需 10 条人类轨迹即可将未见物体成功率从 57.8% 提升至 86.7%；长时程收桌任务的 IF 设置成功率达 97.5%（π0 为 53.8%）；衣物晾挂任务在 Basic、Position 和未见衣物设置下平均任务进度分别为 86.7%、83.9% 和 75.8%。消融显示 DiT 中的 RMSNorm 与任务状态监督对指令跟随能力贡献显著。

**阅读价值：**可用于了解 VLA 模型的架构设计细节（KV cache 复用、AdaLN 时间步注入、RMSNorm 稳定训练）、多源数据协同训练配方、无效指令拒绝机制的设计，以及 VR 人类轨迹做少样本跨本体迁移的数据采集效率对比，适合机器人策略学习研究与工程实践参考。

**证据与限制：**所有结果为报告自报的真实机器人实验，在特定任务和物体集合上评测，环境布局经预捕获掩码控制以保证可比性；GR-3 在涉及全新概念的未见指令上仍会犯错，抓取未见形状物体存在困难，且作为模仿学习方法在分布外状态可能卡住并无法从失败中恢复。报告日期为 2025 年 9 月 23 日，与 π0 的对比基于其官方开源实现逐任务微调。

[原文](https://arxiv.org/pdf/2507.15493)
