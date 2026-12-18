# 迈向 AI 原生 SDLC 的起点：前置条件与三步走路线图

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-17

该文是 AI-native SDLC playbook 的入门扩展，回答企业如何开始转型。前置条件包括团队每周在真实工作中使用 Claude Code、代理能读取代码库与工单系统、会话遥测导出到已监控系统、先设置沙箱限制（Anthropic 内部沙箱减少了 84% 权限提示）、一键运行测试与构建、指定 DRI 和高管支持者。之后按三步执行：工程、安全、产品与发布对齐可测量的速度和质量总目标并划分探索/常规/关键三级风险，用近一至三个月数据找出等待最长的瓶颈阶段，最后由一个团队在真实变更上修复该瓶颈，先以 shadow 模式验证再对照基线扩展。

### 用途

为技术和管理者提供可直接落地的启动清单：六项前置条件检查表、各阶段（计划、设计、构建、测试、部署、维护）的等待时间测量表与爬/走/跑三档演进方案，以及试点 30 天后按速度与回退率的四象限决策图，可用于规划本组织的 AI 原生 SDLC 试点；附录还给出遗留系统、大型 monorepo 和多仓库场景的具体起步建议。

### 证据与限制

文中数据（如 PR 翻倍、回退率下降 40%、沙箱减少 84% 提示）来自 Anthropic 内部经验或 Stripe、Intercom 等案例的自报结果，属企业自身报告而非独立评测；文中多处功能（如 Claude Approvals、PR Steward、Claude Security）标注为 beta 或当时状态，Claude Ship 不支持 Zero Data Retention、HIPAA 配置和客户管理密钥；原文明确不承诺一次性解决所有瓶颈，每修复一个瓶颈会出现新的瓶颈。

[原文](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start)
