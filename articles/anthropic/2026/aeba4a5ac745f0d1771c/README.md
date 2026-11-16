# Claude Code auto mode：用分类器替代人工审批的权限自动模式设计

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-25

博客介绍 Claude Code 新的 auto mode：在默认沙箱与 --dangerously-skip-permissions 之间提供中间方案，将审批委托给基于模型的分类器。系统分两层：服务端 prompt-injection 探针扫描工具输出，输出层的 transcript 分类器（运行于 Sonnet 4.6）先做单 token 快速过滤，被标记后再用思维链复核，只对项目外 shell、网络请求等高风险动作判定。分类器按设计剔除助手消息与工具输出，仅见用户消息和工具调用。评测显示部署管线端到端误报率从 8.5% 降至 0.4%，真实过度积极动作（n=52）漏报率 17%。

### 用途

了解代理式权限系统的威胁模型、分层分类器架构与设计权衡（如剔除助手文本防注入、两阶段降低误报与缓存复用、子代理交接检查、3 次连续拒绝即升级人工），可参考用于构建自动审批或代理安全防护机制。

### 证据与限制

数据来自 Anthropic 内部真实流量（n=10,000）与小规模标注集（n=52，作者承认偏小），漏报率 17% 意味着仍有危险动作可通过；官方明确说明该模式不适合高风险基础设施场景下替代细致的人工审查，分类器对授权范围（blast radius）的判断仍是主要失败模式。

[原文](https://www.anthropic.com/research/claude-code-auto-mode)
