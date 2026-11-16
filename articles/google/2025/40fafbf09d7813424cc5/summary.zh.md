---
article_id: 40fafbf09d7813424cc5
source_content_hash: d5a6abb94e904397ec326be04795bc6b5eebccd1c51f2c51544dce339fe6a61e
generated_at: '2026-11-16T15:43:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d5a6abb94e904397ec32
source_anchor: a local action decoder running on the robot’s onboard computer
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:14+00:00'
  source_content_hash: d5a6abb94e904397ec326be04795bc6b5eebccd1c51f2c51544dce339fe6a61e
  reading_scope: full_text
---

# Gemini Robotics 技术报告：基于 Gemini 2.0 的机器人视觉-语言-动作模型

报告介绍基于 Gemini 2.0 构建的机器人模型家族：Gemini Robotics-ER 是增强具身推理（ER）能力的 VLM，支持 2D/3D 目标检测、开放词汇指向、轨迹与抓取预测及多视角对应，在自建的 ERQA 基准（400 道多选题）上 Gemini 2.0 Pro Experimental 取得 48.3（加 CoT 达 54.8），并在 SUN-RGBD 3D 检测上以 48.3 AP@15 刷新纪录；Gemini Robotics-ER 可通过代码生成零样本或上下文少样本方式直接控制 ALOHA 2 双臂机器人（ICL 下真机平均成功率 65%）。Gemini Robotics 则是端到端 VLA 模型，由云端骨干（蒸馏自 Gemini Robotics-ER，响应延迟低于 160ms）和机器人端动作解码器组成，端到端延迟约 250ms，有效控制频率 50Hz；模型在 12 个月收集的数千小时 ALOHA 2 遥操作数据加多模态数据上训练，在 20 个开箱即用任务中一半成功率超过 80%，并在视觉、指令、动作三类泛化测试中优于 π0 重实现和多任务扩散策略基线。经微调 specialize 后可完成折纸狐狸、装午餐盒（100% 成功率、耗时 2 分钟以上）等长时程灵巧任务，从约 100 条演示即可学会新短任务，并能适配双臂 Franka 与 Apptronik Apollo 人形等新机器人本体。报告还讨论语义动作安全，发布 ASIMOV 安全数据集并采用宪法式方法做安全后训练。

**阅读价值：**了解如何将前沿 VLM 的多模态推理转化为机器人低层控制的完整技术路线，包括模型架构（云端骨干+本地动作解码）、数据配方、零样本/少样本控制方法、泛化评测设计（85 个任务的三大泛化轴）和安全评测框架；ERQA 基准和 ASIMOV 数据集可供具身推理与机器人安全研究复用。

**证据与限制：**所有结果为 Google DeepMind 自报，实验主要基于 ALOHA 2 及少量 Franka、Apollo 平台，任务以桌面短时程操作为主；报告承认模型在长视频空间定位、精细数值预测（点与框精度）以及多步推理与灵巧执行结合上仍有不足，新本体的适配仍是初步实验；成功率基于有限试验次数（多为 10-20 次），报告未涉及长期部署或家庭/工业真实环境验证。

[原文](https://arxiv.org/pdf/2503.20020)
