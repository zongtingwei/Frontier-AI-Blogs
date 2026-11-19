# 两项设置使 OpenAI 模型在 ARC-AGI-3 基准上得分提升约三倍

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-29

博客介绍 OpenAI 在 ARC-AGI-3 二维解谜游戏基准上发现 GPT-5.6 Sol 得分偏低（官方 harness 下公共集 13.3%）后，诊断出问题来自测试 harness：每步动作后丢弃私有推理、并用滚动截断丢弃早期历史。改用 Responses API 保留推理并用 compaction 替代截断后，得分升至 38.3%，输出 token 减少约 6 倍。官方报告称两者结合使得分约提升 3 倍。

### 用途

帮助 API 开发者了解保留推理（retained reasoning）与 compaction 两项设置对长程交互任务成绩的影响，以及基准成绩可能受 harness 设计而非模型能力本身影响；文中给出选型建议：使用 Responses API、保留推理、启用 compaction。

### 证据与限制

数据来自 OpenAI 自报，基于其自建 harness 与官方游玩日志估算的人类基线（约 48%）；结果针对 ARC-AGI-3 公共任务集与 GPT-5.6 Sol 模型，未必适用于其他基准或模型；这是企业自报效率，而非第三方独立复现。

[原文](https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores)
