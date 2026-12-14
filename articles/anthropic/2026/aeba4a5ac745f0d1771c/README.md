# Claude Code auto mode 构建解析：用分类器替代逐条权限审批

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-25

博客介绍 Claude Code 的 auto mode：输入层用提示注入探针扫描工具输出，输出层用运行在 Sonnet 4.6 上的两阶段 transcript classifier（先单 token 快筛，再按需推理）审批 shell、网络请求等有风险操作，项目内文件编辑等低风险操作直接放行。在 10,000 条真实内部流量上端到端误报率 0.4%，在 52 个真实过度主动行为上漏报率 17%，在 1,000 条合成数据外泄任务上另行测试召回；误报通过重试机制恢复，连续 3 次或累计 20 次拦截则升级人工。分类器仅见用户消息与工具调用，剥离助手文本与工具输出以增强注入鲁棒性。

### 用途

适合评估或搭建 agent 自动审批机制时参考：其分层放行设计、可定制的环境/拦截/例外三类配置槽位、以及两阶段分类的成本-召回权衡思路可直接借鉴；17% 漏报的具体失败模式（识别了危险但误判用户授权范围）也为威胁建模提供实例。

### 证据与限制

评测基于 Anthropic 内部流量与自建数据集，其中真实过度主动行为样本仅 52 条；博客自报性能数据未含外部独立验证。博客明确指出 auto mode 不是高风险基础设施下细致人工审批的替代品，残留风险仍需用户自行判断。

[原文](https://www.anthropic.com/research/claude-code-auto-mode)
