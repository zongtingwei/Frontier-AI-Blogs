---
article_id: 527fa4738dcd75e9f00a
source_content_hash: 30ccbc4eb284b450e659a54343ed84ade62f7c6c45e522f62a067595e3cc0032
generated_at: '2026-11-13T06:49:34+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: accd15ab38f6bc
source_anchor: When they must drive the joints themselves they mostly fail.
validation: schema, Chinese text, exact source anchor, source version
---

# Claude 机器人实验：控制接口如何影响具身能力

研究比较多家模型在经典控制、机器人运动与机械臂操作中的表现，涵盖直接动作、编写控制器、训练强化学习策略及监督预训练策略。结果显示，新模型总体进步，但能力高度依赖机器人形态与接口：低层操作完整成功率仅为0至5.5%，接入预训练策略或方向工具后明显改善。标准机械臂任务中，语言模型监督仍弱于策略单独运行，部分新任务则出现增益。

**阅读价值：**为机器人能力评测与系统设计提供参考：应把控制接口、感知辅助、预训练策略和延迟条件纳入评估，避免仅凭裸模型表现推断整套系统能力。

**证据与限制：**多数结果来自仿真，部分控制实验暂停模拟器以排除推理延迟，不能等同实时控制；真实 Go2 试验数量有限，空间记忆、长程规划及稳定执行仍明显不足。

[原文](https://www.anthropic.com/research/claude-plays-robotics)
