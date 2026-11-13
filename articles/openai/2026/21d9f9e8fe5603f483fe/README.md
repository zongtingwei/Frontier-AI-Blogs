# 借助 Daybreak 扩大网络防御能力

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-21

文章介绍 Daybreak 下从初步调查、拉取请求审查、仓库扫描到漏洞积压分诊和补丁验证的防御工作流，并说明 Codex Security 插件、CLI、SDK 与持续监控的分工。其核心是结合代码路径、复现输出和回归测试判断漏洞是否成立，再由工程师审查修复。文章还介绍多仓库批量扫描、CI 集成，以及高级网络能力的授权范围和隔离要求。

### 用途

帮助安全团队按现有任务选择接入点，将告警转化为有证据、可审查、可验证的修复队列，并接入原有扫描与工单系统。

### 证据与限制

扫描规模是官方既往报告，不证明检出准确率或修复效果；部分能力当时处于研究预览，补丁和复现并非总能完成，成本估计也不是硬性支出上限。

[原文](https://developers.openai.com/blog/scaling-cyber-defenders-with-daybreak)
