---
article_id: 81d0c85c06049176cc9f
source_content_hash: ed3b2d59612c197463c4ccb1db608895b789b0b77c605e223fab70944ee9bba7
generated_at: '2026-11-16T15:42:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ed3b2d59612c197463c4
source_anchor: ranks 1st overall on EWM- Bench and DreamGen Bench, outperforms all
  open-source models on WorldModelBench
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:20+00:00'
  source_content_hash: ed3b2d59612c197463c4ccb1db608895b789b0b77c605e223fab70944ee9bba7
  reading_scope: full_text
---

# Qwen-RobotWorld 技术报告：以语言条件视频生成统一具身世界建模

Qwen Team 的技术报告介绍 Qwen-RobotWorld，一个以自然语言为统一动作接口的语言条件视频世界模型，覆盖机器人操作、自动驾驶、室内导航与人到机器人迁移四类具身场景。架构采用60层双流 MMDiT（MMDiT 20B），将冻结 Qwen2.5-VL（7B）的语义编码与 Wan-VAE 视频潜码通过逐层联合注意力融合，并配合非对称3D RoPE（16/56/56 维）与 Scene2Robot 三段条件机制支持跨具身视频编辑。数据方面构建 EWK 语料：约860万视频-文本对、超2亿帧，通过动作-语言映射框架将20余种机器人形态、500余类动作标准化为语言接口；操作数据约590万样本（其中约160万为2–4视角拼接），另含约20万驾驶样本（Waymo、NVIDIA PhysicalAI-AD、Bench2Drive、Sekai，共约2405小时）与 VLNVerse 6064条导航轨迹。训练采用通用+专家两阶段课程，先联合 T2I/T2V/TI2V 建立通用视觉先验，再按四阶段混合（具身70%、通用30%，操作占具身约90%采样权重）注入具身专精，使用 flow matching 目标与 Megatron-LM 混合并行训练。评测上报告称在 EWMBench 总分第一（4.60，HSD 0.566 高出第二名33%）、DreamGen Bench 第一（4.952）、WorldModelBench（8.99）与 PBench（0.804）为开源最佳，并在 RoboTwin-IF 上展示零样本泛化与多视角一致性。

**阅读价值：**了解如何用语言动作接口统一异构具身动作表示、构建大规模跨具身视频-文本语料（五层分层标注与质量过滤流程可复用），以及双流 MMDiT + 3D RoPE + 多视角拼接训练的具体实现细节；报告提出的三个应用方向（策略训练合成数据、策略评估虚拟环境、语言引导规划）可作为具身世界模型落地的参考框架。

**证据与限制：**所有性能数字为报告作者自报的基准评测结果，部分基准的指令跟随评分以 Qwen2.5-VL 自家模型作为评估器，存在评估器相关性；WorldModelBench 与 PBench 上的常识/画质劣势被归因于较低输出分辨率。报告展示的视频生成质量与多视角一致性为定性案例，未包含下游真实机器人策略训练或闭环控制的实验验证；模型权重与 EWK 数据集在报告中未说明已公开。评测基准规模有限（如 EWMBench 仅21个样本）。

[原文](https://qianwen-res.oss-accelerate.aliyuncs.com/qwenrobot/papers/Qwen_RobotWorld.pdf)
