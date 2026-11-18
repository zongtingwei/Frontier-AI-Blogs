# Gemini代理的五层纵深防御机制

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-17

博客以核查389美元电费为例，拆解Gemini代理的五层防护：硬件隔离microVM、覆盖输入、模型和外链的提示注入防御、检查命令和文件的Policy Guardian、实时审查高影响动作的Action Safety Agent，以及登录等敏感步骤的用户接管。官方称，发布前红队用文档、邮件和网页中的隐藏注入测试泄密、绕过确认和沙箱滥用，并将发现转为持续自动化测试。

### 用途

可用于梳理代理系统在运行隔离、不可信内容处理、代码执行、外部动作和人工接管上的控制分工，也为设计红队场景与持续回归测试提供具体参考。

### 证据与限制

文章描述的是官方架构与设计目标，不是独立安全认证；明确承认没有检测器能捕获所有注入，因此仍依赖确定性外链规则、确认和多层兜底。红队测试及持续审查不能证明新能力或边缘攻击均被阻断。

[原文](https://blog.google/security/how-geminis-defense-in-depth-approach-works)
