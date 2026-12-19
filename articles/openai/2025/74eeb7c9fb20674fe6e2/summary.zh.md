---
article_id: 74eeb7c9fb20674fe6e2
source_content_hash: 20e90d8092fa9f80ad37082b1d46489175b240fcb3724b64a9bedb8447c115f7
generated_at: '2026-12-19T06:32:44+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 20e90d8092fa9f80ad37
source_anchor: a model that combines GPT‑4o's vision capabilities with advanced reasoning
  through reinforcement learning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:32:44+00:00'
  source_content_hash: 20e90d8092fa9f80ad37082b1d46489175b240fcb3724b64a9bedb8447c115f7
  reading_scope: full_text
---

# Computer-Using Agent（CUA）：通过图形界面操作电脑与浏览器

博客介绍 CUA，一个结合 GPT-4o 视觉能力与强化学习训练的推理模型，通过处理屏幕像素并用虚拟鼠标键盘操作 GUI，无需专用 API 即可完成数字任务。当时基准成绩为 OSWorld 38.1%、WebArena 58.1%、WebVoyager 87%，均优于此前 SOTA，但仍低于人类水平（OSWorld 72.4%）。CUA 当时以 Operator 研究预览形式向美国 Pro 用户提供，官方报告在陌生 UI、文本编辑上成功率偏低（如 html5editor 任务 4/10），对含详细操作提示的提示词成功率更高。

**阅读价值：**了解 CUA 的感知—推理—行动迭代循环工作机制、各基准具体成绩与已知强弱项，以及针对误用、模型错误、提示注入攻击和前沿风险的多层安全缓解设计，可用于评估 GUI 操作型 agent 的能力边界与安全策略。

**证据与限制：**当时为研究预览阶段，官方明确表示并非所有场景都可靠；基准与 Operator 内实测均为官方自报结果，人类成绩来自第三方基准论文；仅在特定任务类别和少量尝试次数下验证。

[原文](https://openai.com/index/computer-using-agent)
