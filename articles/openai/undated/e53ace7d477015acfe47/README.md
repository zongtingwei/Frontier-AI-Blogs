# OpenAI CUA 计算机使用代理评测补充信息报告

[OpenAI 报告目录](../../../../indexes/zh/openai/reports.md) · [原始 PDF](files/5e363a2c8df92e785865700e4056fab88d36aba3f0fea19e4d331bd7b47e0b89.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

该报告是 OpenAI 于 2025 年 1 月发布的 CUA（Computer Using Agent）评测补充说明，介绍评测环境、提示词、采样与评分流程。环境方面，WebArena 和 WebVoyager 在 operator 浏览器中运行而非 playwright 浏览器，因模型依赖视觉动作空间导航且无控制导航的工具调用；OSWorld 使用作者提供的 VMWare Ubuntu 虚拟机，将 dock 放屏幕右侧以小幅提升性能。提示方面，WebArena 为每个网站提供含网站操作技巧的定制提示词，并统一要求以 '''Answer:<答案>''' 格式输出，任务不可行时返回 N/A；OSWorld 使用告知禁用工具、提供账户密码和鼓励复制粘贴等通用提示；WebVoyager 则直接使用基准问题不附加信息。采样默认 temperature 0.6、最多 200 步的 pass@1 自回归采样。WebVoyager 用 gpt-4o 自动评分，因真实网站内容随时间变化，评测时移除了 35 个失效任务。

### 用途

可用于复现或对比 CUA 类视觉操作代理在 WebArena、OSWorld、WebVoyager 上的评测设置，了解提示词工程（网站技巧提示、答案格式约束）、采样参数与评分协议对基准成绩的影响，以及使用真实网站评测的时效性问题。

### 证据与限制

报告仅描述评测方法，不含模型性能数值；WebVoyager 基于真实网站且移除了 35 个失效任务，不同时间的评测结果不可直接比较；结果基于特定环境配置（如 dock 位置、禁用的 computer 工具、给定密码与提示词），换用其他设置可能导致成绩差异。

[原文](https://cdn.openai.com/cua/CUA_eval_extra_information.pdf)
