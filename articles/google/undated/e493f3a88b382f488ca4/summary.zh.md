---
article_id: e493f3a88b382f488ca4
source_content_hash: 7215aacc55361445bcd9ea13e9c05efe4e06374ea984153071855ec4ff7c73db
generated_at: '2026-11-16T15:47:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7215aacc55361445bcd9
source_anchor: we collect over 26k episodes for 5 real tasks, on 10 different robots
  in 2 different buildings
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:23+00:00'
  source_content_hash: 7215aacc55361445bcd9ea13e9c05efe4e06374ea984153071855ec4ff7c73db
  reading_scope: full_text
---

# ALOHA Unleashed：大规模模仿学习实现双臂灵巧操作的技术报告

报告提出 ALOHA Unleashed，一套在 ALOHA 2 双臂遥操作平台上以模仿学习训练灵巧策略的方案。方法是在约 8 个月内通过 35 名非研究人员操作员，在 2 栋楼 10 台机器人上为 5 个真实任务收集超过 26,000 条演示（另有 3 个仿真任务超 2,000 条），每个任务单独训练一个 Transformer 编码器-解码器 Diffusion Policy：4 路 RGB 图像经 ResNet50 编码，扩散去噪器输出 50 步动作块（约 1 秒），开环执行，Base 模型共 217M 参数，推理一次完整去噪在 RTX 4090 上耗时 0.043 秒。5 个真实任务包括挂衬衫、系鞋带、机器人手指更换、齿轮插入和随机厨房堆叠，20 次试验的成功率分别为 ShirtEasy 75%/ShirtMessy 70%、LaceEasy 70%/LaceMessy 40%、FingerReplace 75%、GearInsert 三阶段 95%/75%/40%、RandomKitchen 三阶段 95%/65%/25%。消融显示扩散损失明显优于 L1 回归（ShirtMessy 上 70% 对 25%），适度按回合时长过滤数据可提升低数据量下的表现（30% 提升至 55%）。模型还表现出对未见衬衫、未见机器人和新环境的部分泛化，以及恢复重试、相对夹爪控制和模式切换等学得行为。

**阅读价值：**为研究者提供可复用的灵巧操作模仿学习配方细节：数据收集规程（协议文档公开）、模型架构与训练超参、数据量与数据质量消融结论，以及扩散策略相对 ACT 回归的适用条件，可用于设计大规模遥操作数据收集与策略训练流程。

**证据与限制：**结果基于报告自报的评测设置：每个任务独立训练一个模型（非多任务单模型），每任务成功率基于 20 次真实试验（仿真 50 次），样本量有限且 GearInsert 与 RandomKitchen 按任务进度分阶段统计。策略每 1 秒重规划，作者指出可能不适合高反应性任务；每任务需要数千条人工演示，收集成本高；对训练分布外的初始状态（如衬衫翻面 180 度、鞋带缠绕）普遍失败。泛化观察属于个案展示，非系统性评测。

[原文](https://aloha-unleashed.github.io/assets/aloha_unleashed.pdf)
