---
article_id: d522c7a52cee1fb6e86d
source_content_hash: 3d5f21cd40a427d4c7deb3c1812019614e895e34f0dfa6810a7244f99c2a3c5e
generated_at: '2026-11-19T05:32:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3d5f21cd40a427d4c7de
source_anchor: Gemini 4 Hydrogen achieved a 68.1% Pass@1 rate (above Gemini 4 Argon's
  65.0%)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:32:09+00:00'
  source_content_hash: 3d5f21cd40a427d4c7deb3c1812019614e895e34f0dfa6810a7244f99c2a3c5e
  reading_scope: full_text
---

# Gemini 4 Hydrogen 安全与安保报告

报告介绍 Gemini 4 系列模型 Gemini 4 Hydrogen 的安全、安保与对齐测试结果（2026年11月）。该模型在内部通用能力指数（GCI v2）Material Capability Change 评估中较 Gemini 4 Argon 能力下降，未触发全面关键能力评估要求；针对性测试后判定未达到 CBRN 与网络安全 CCL，但达到两者的 CCL 告警阈值，化学/放射/核 TCL、有害操纵 CCL 与 ML R&D CCL 结论自 Argon 延续，Stealth and Situational Awareness TCL 未测试但按已达标做保守假设并部署 AI 控制与监控。对齐方面：反事实重放基准通过率 81.1%（Carbon 55.4%、Argon 27.0%），代理诚实基准通过 94%，谄媚性（superficiality）为已测 Gemini 模型最低，闭卷基准错误/幻觉率较 3.8 Flash 降低 2.8 倍。网络安全：CWE-bench v2 上 68.1% Pass@1（高于 Argon 的 65.0%），单次 rollout 成本约降三分之二（$2.63 vs $7.85）；ExploitBench（41 个 Chrome V8 漏洞）达成 84.6% 能力，高于 3.8 Flash Cyber 的 30%、低于 Carbon 的 97%。间接提示注入方面在工具使用、RAG、计算机使用与编码代理四类评估中显著优于 3.8 Flash，接近 Carbon。

**阅读价值：**可用于了解该报告当时对模型前沿风险阈值判定、误用防护（覆盖率与越狱鲁棒性，如静态网络越狱 QSR 1.5%/OSR 20%）、CoT 可监控性与安全缓解层级的官方自评方法与数据；CWE-bench v2 与 ExploitBench 结果可作防御性审计工具选型参考。

**证据与限制：**报告为 Google 官方自评，评测多为无外置防护的内在能力测量，CBRN 评估基于较早 checkpoint 且承认实验室访问等现实瓶颈未计入；对抗鲁棒性以增加攻击摩擦为目标而非完全消除绕过，防护效果与阈值判定依赖内部 GCI、CCL/TCL 方法定义，无法独立验证；健康相关结果为模型评测分数，不代表临床疗效。

[原文](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_hydrogen_safety_report.pdf)
