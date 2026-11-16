---
article_id: c3b6e210e9fc47330a5d
source_content_hash: f1bf696f7428016fd3f7901297cd39561c4e5c6f8cdb92928042d26787ec5227
generated_at: '2026-11-16T15:42:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f1bf696f7428016fd3f7
source_anchor: GR-3 is a large-scale vision-language-action (VLA) model. It showcases
  exceptional
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:53+00:00'
  source_content_hash: f1bf696f7428016fd3f7901297cd39561c4e5c6f8cdb92928042d26787ec5227
  reading_scope: full_text
---

# GR-3 技术报告：基于视觉-语言-动作模型的通用机器人操作策略

报告介绍字节跳动 Seed 提出的 GR-3，一个 4B 参数的端到端视觉-语言-动作（VLA）模型，基于 Qwen2.5-VL-3B-Instruct 与动作扩散 transformer（DiT），采用 flow matching 预测动作块，控制双臂移动机器人 ByteMini（22 自由度）。训练配方包括三部分：与网络规模视觉-语言数据共训练以提升对未见物体和抽象概念指令的零样本泛化；用 VR 设备（PICO 4 Ultra Enterprise）采集人类轨迹实现少样本适应，每小时约可采集 450 条，快于遥操作采集的约 250 条；以任务状态辅助监督（Ongoing/Terminated/Invalid）和 DiT 内 RMSNorm 提升指令遵循能力。真实世界实验涵盖可泛化抓放、长时程餐桌清理和布料悬挂三项任务：在未见指令上成功率从 π0 的 40% 提至 77.1%，未见物体从 40% 提至 57.8%；每物体仅 10 条人类轨迹可将未见物体成功率提至 86.7%；IF 设置餐桌清理成功率 97.5%（π0 为 53.8%），布料悬挂任务进度 Basic 86.7%。

**阅读价值：**可用于了解 VLA 模型的架构设计（mixture-of-transformers、KV cache 复用、AdaLN 时间步注入）、多源数据共训练配方、人类轨迹少样本迁移与指令遵循增强技巧，以及双臂移动机器人系统的硬件与控制细节；报告中的消融实验（RMSNorm、任务状态、共训练）可作为设计参考。

**证据与限制：**结果均为报告自报的真实世界评测，基于特定 ByteMini 硬件和自建数据集，基线 π0 仅在相同任务数据上微调，非统一第三方评测。模型仍会在涉及新概念/新物体的未见指令上犯错，难以抓取未见形状物体，模仿学习在分布外状态可能卡住且无法从失败中恢复。

[原文](https://arxiv.org/pdf/2507.15493)
