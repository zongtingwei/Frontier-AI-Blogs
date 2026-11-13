---
article_id: fed198f10f4df35b5cc4
source_content_hash: da04e95384c9d6e2474c04b6a6ffbca75514db55841069ddce06c0b64f0b099f
generated_at: '2026-11-13T07:12:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: f34ede57dc4465
source_anchor: Aardvark continuously analyzes source code repositories to identify
  vulnerabilities, assess exploitability, prioritize severity, and propose targeted
  patches.
validation: schema, Chinese text, exact source anchor, source version
---

# Aardvark：OpenAI 的智能体安全研究工具

文章介绍当时处于私测阶段、由 GPT‑5 驱动的 Aardvark，通过仓库威胁建模、提交扫描、沙箱验证和 Codex 补丁建议协助发现与修复漏洞。官方报告其在特定基准仓库中识别了 92% 的已知及人工植入漏洞，开源项目发现中有十项获得 CVE 编号；页面后续更新注明，2026 年 3 月该工具更名为 Codex Security，并以研究预览形式推出。

**阅读价值：**可供安全团队参考持续漏洞分析流程，尤其是将可利用性验证、修复建议与人工审查结合的设计。

**证据与限制：**92% 是特定基准的检出结果，未给出完整样本构成或误报率，不能外推为所有仓库的检测能力；CVE 编号也不代表所有发现的严重程度或修复成效。

[原文](https://openai.com/index/introducing-aardvark)
