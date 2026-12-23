# Opus 5.6 使用指南：大型任务、视觉输入与运行时间控制

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-21

博客介绍 Opus 5.6 相比 Opus 5.5 在读图纸截图、3D/动画/游戏、鼠标精确操作上更可靠，并给出五条使用建议：交出完整任务并附自检方式、直接给图而非文字描述、预留跟进消息、明确测试量、Pro 用户先试简单任务。文中用棋类引擎、建筑维修图纸报价、电路板改版、144 块拼图等任务对比两模型表现，并说明 Opus 5.6 自检更多导致部分任务耗时更长，可用 CLAUDE.md 规则或设定目标时长控制。

### 用途

可按文中五条建议调整提示词写法，参考 CLAUDE.md 示例限制测试次数，并按博客给出的任务-模型选择表决定用 Opus 5.6、Sonnet 5.6 还是 Fable 5.2；自建 harness 者可参考 API 设置要点。

### 证据与限制

所有对比为官方在特定提示词与限时条件下的自报测试结果（多数为 5 次运行），不代表所有任务；Opus 5.6 不直接生成图像视频，只生成渲染代码；部分基准（如电路板中孔改动）官方承认可能对 Opus 5.5 不公平；Team/Enterprise 上 computer use 处于 beta 且需 owner 开启。

[原文](https://claude.dev/blog/getting-the-most-out-of-opus-5-6)
