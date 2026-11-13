---
article_id: d346a1aa6260ba52fc02
source_content_hash: 21ad73f167f2570a822a486c9ba587d6143e30915ad172b4d98585111d6e67bf
generated_at: '2026-11-13T07:54:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2e8e01345af147
source_anchor: Universe exposes a wide range of environments through a common interface
validation: schema, Chinese text, exact source anchor, source version
---

# Universe：跨游戏与应用的智能体训练平台

文章介绍当时发布的 Universe，通过 VNC 将屏幕像素和键鼠操作统一为智能体接口，并以容器和奖励通道接入游戏、网页及其他应用。首批环境包含1,000个 Flash 游戏，其中100个具备奖励函数，另有浏览器任务等环境。作者报告部分游戏和网页任务可由强化学习或人类示范学习解决，同时将跨任务经验迁移与通用问题求解列为尚待实现的目标。

**阅读价值：**为构建基于图形界面的智能体实验平台提供参考，具体涉及远程环境封装、人类示范采集、分数识别及延迟处理。

**证据与限制：**统一接口不代表智能体已经能完成所有应用任务；部分游戏仅取得接入许可，迁移基准和数据发布仍属计划，文中结果也不证明通用智能已实现。

[原文](https://openai.com/index/universe)
