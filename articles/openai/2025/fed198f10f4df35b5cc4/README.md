# Aardvark：OpenAI 的智能体安全研究工具

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-10-30

文章介绍当时处于私测阶段、由 GPT‑5 驱动的 Aardvark，通过仓库威胁建模、提交扫描、沙箱验证和 Codex 补丁建议协助发现与修复漏洞。官方报告其在特定基准仓库中识别了 92% 的已知及人工植入漏洞，开源项目发现中有十项获得 CVE 编号；页面后续更新注明，2026 年 3 月该工具更名为 Codex Security，并以研究预览形式推出。

### 用途

可供安全团队参考持续漏洞分析流程，尤其是将可利用性验证、修复建议与人工审查结合的设计。

### 证据与限制

92% 是特定基准的检出结果，未给出完整样本构成或误报率，不能外推为所有仓库的检测能力；CVE 编号也不代表所有发现的严重程度或修复成效。

[原文](https://openai.com/index/introducing-aardvark)
