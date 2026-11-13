# 网络防御准备窗口收窄之际，扩展Daybreak访问计划

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-10

文章介绍当时扩展的Daybreak双层访问机制：Blue面向常规授权防御，Red提供专用网络安全模型GPT‑5.6‑Cyber。官方内部评估报告，该模型对高级双用途请求的完成率达95.0%，并在部分漏洞利用与零日漏洞任务上提升，但在报告撰写及标准轮数的ExploitBench上未全面超过GPT‑5.6 Sol。文章还报告经研究人员验证并协调披露的V8漏洞发现，以及身份核验、监控和隔离等访问措施。

### 用途

帮助安全团队区分减少拒答、实际任务能力和报告质量，参考不同授权工作所需的模型、访问层级与执行边界。

### 证据与限制

请求完成率不等于漏洞利用成功率；多项结果来自内部评测，推理预算也有差异。真实漏洞发现为官方报告，部分问题仍在披露修复中，完整系统卡当时尚未发布。

[原文](https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows)
