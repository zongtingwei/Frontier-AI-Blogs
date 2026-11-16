---
article_id: 59d2e8ab0c56735324db
source_content_hash: 573342eacc08e8dbb8405f693ed6a656c047c395cade5bb90f61a546408a4b0b
generated_at: '2026-11-16T15:43:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 573342eacc08e8dbb840
source_anchor: we express the actions as text tokens and incorporate them
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:53+00:00'
  source_content_hash: 573342eacc08e8dbb8405f693ed6a656c047c395cade5bb90f61a546408a4b0b
  reading_scope: full_text
---

# RT-2 技术报告：视觉-语言-动作模型将网络知识迁移到机器人控制

该报告提出视觉-语言-动作（VLA）模型 RT-2，将机器人动作离散化为 256 个 bin 并编码为文本 token，与图像和指令一起纳入统一的 next token prediction 训练目标，使预训练 VLM 可直接输出低层控制动作。报告基于 PaLI-X（5B/55B）和 PaLM-E（12B）两个骨干，在约 10B 图文对筛出的网络 VQA 数据与 13 台机器人历时 17 个月收集的办公室厨房演示数据上进行 co-fine-tuning，机器人数据在训练混合中约占 50%（PaLI-X）或 66%（PaLM-E）。在约 6000 次真实机器人评测中，RT-2 在已见任务上与 RT-1 相当，但在未见物体、背景和环境的泛化上平均约为 RT-1 和 MOO 的 2 倍、其他基线的 6 倍；在符号理解、推理（含数学、多语言）和人物识别等涌现能力评测中，最佳 RT-2-PaLI-X-55B 平均成功率 60%，约为次优基线 RT-1 的 3 倍以上。消融显示 co-fine-tuning 优于仅在机器人数据上微调，从零训练 5B 模型几乎失败，模型增大也提升泛化。加入 chain-of-thought 数据增强（先输出自然语言 Plan 再输出动作）后，模型可完成即兴工具选择（如用石头当锤子）等多阶段语义推理。

**阅读价值：**为将网络级 VLM 预训练直接迁移到低层机器人闭环控制提供了具体可复用的配方：动作 token 化方案（PaLI-X 用整数 token、PaLM-E 覆盖 256 个低频 token）、co-fine-tuning 数据配比、输出词表约束以及多 TPU 云端部署实现 1-3 Hz（55B）或约 5 Hz（5B）实时推理的做法，可供研究者在设计 VLA 模型和泛化评测（未见物体/背景/环境与涌现能力分类）时参考。

**证据与限制：**模型物理技能仍局限于机器人数据中见过的技能分布，无法习得新动作（如用毛巾擦拭、工具使用），在按特定部位抓取、灵巧精细动作和多层间接推理上表现不佳；55B 模型推理仅 1-3 Hz，计算成本高，实时性可能成为高频控制瓶颈；可用 VLM 数量有限。所有结果来自 Google DeepMind 自有的机器人和网络数据条件下的自报评测，Language-Table 为仿真结果，涌现能力样本量较小（每条指令约 5 次），结论不能直接外推到其他机器人平台或场景。

[原文](https://robotics-transformer2.github.io/assets/rt2.pdf)
