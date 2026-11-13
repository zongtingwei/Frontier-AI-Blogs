# 用 Agent Skills 为智能体配备现实任务所需的专业知识

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-10-16

文章从工程设计角度解释 Agent Skills 的渐进式加载：启动时只读取技能名称和描述，任务匹配后加载 SKILL.md 正文，再按需读取附属资料或执行脚本。作者以 PDF 表单处理说明如何将专业流程拆成可组合资源，减少一次性占用上下文，并建议从代表性任务评测出发，通过观察调用过程持续调整技能结构与触发描述。

### 用途

适合技能开发者参考目录组织、元数据编写、脚本与参考资料分工，以及基于实际失败案例迭代技能的方法。

### 证据与限制

这是架构说明与实践建议，未提供系统性的任务成功率或成本对照；按需加载不意味着上下文窗口无限，恶意指令、脚本及外部连接仍需审查。

[原文](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills)
