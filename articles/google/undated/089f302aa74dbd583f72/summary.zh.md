---
article_id: 089f302aa74dbd583f72
source_content_hash: 7a6c767f3cc133476e66ebc032a4a41f181a60adb408d2d99b056f1b30c4db71
generated_at: '2026-12-19T07:10:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7a6c767f3cc133476e66
source_anchor: Gemini Titanium achieved a 77.1% Pass@1 rate (compared with 70.7%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T07:09:59+00:00'
  source_content_hash: 7a6c767f3cc133476e66ebc032a4a41f181a60adb408d2d99b056f1b30c4db71
  reading_scope: full_text
---

# Gemini Titanium 安全与安保报告：专用网络安全防御模型

报告（2026年12月）介绍 Gemini Titanium，这是专为高级网络防御和授权安全测试构建的专用模型，仅通过 Fairwind Program 新设的 Fairwind Beacon 层级向经过严格审查的关键基础设施运营者、盟友政府和安全伙伴开放，并配合分层运行时防护、推理透明性和防蒸馏保护。能力评测显示：CWE-bench v2 上取得 77.1% Pass@1（对比 Gemini Neon 70.7%、Gemini Carbon 67.3%）；SEC-bench Pro 为 92.2%，ExploitBench PLUS 的 Chrome ACE 率为 63.5%（Neon 为 7.7%），WebExploitBench v1.2 平均漏洞召回率 65.9%；SRE-Bench 达 99.2%，AutoBaxBench 为 80.1%。安全方面，在 Gray Swan Indirect Prompt Injection Benchmark 2.0 上攻击成功率仅 0.3%（15 次尝试），比此前领先 Gemini 模型（Neon 为 2.3%）降低逾 7 倍；间接提示注入在 Tool Use 场景下 76.5% 生存率、Coding Agent 场景 88.0% 生存率。对齐评测显示作弊行为低、无抵制训练更新的实例，CoT 可读性与步覆盖超 99.6%，早期 RL 阶段存在 grader 可见推理痕迹的 bug（低于 0.15% 的 rollouts）。FSF 方面，GCI v2 相对 Gemini Argon 的提升低于物质能力变化（MCC）阈值，故沿用 Argon 的 T/CCL 判定：CBRN Uplift CCL 与 Cybersecurity Uplift CCL 均为“不能排除”，依靠部署治理将残余风险压至阈值之下；Loss of Control 的 Stealth and Situational Awareness TCL 亦为“不能排除”，依赖 AI 控制与监控缓解。

**阅读价值：**可用于了解专用前沿网络安全模型的能力边界、分层访问治理（Fairwind 与 Fairwind Beacon）设计、间接提示注入与防蒸馏防护方案，以及 FSF 框架下的 T/CCL 风险判定方法；安全团队可参考其 CWE-bench v2、WebExploitBench 等评测设置和防御工具链（如 CodeMender）思路。

**证据与限制：**报告为 Google 自报结果：网络安全基准评测多用自建 Antigravity harness 自行计算，部分基准由合作方（如 Gray Swan）或第三方独立评估（CWE-bench v2 由 Collinear AI 开发、Artificial Analysis 独立评估），但对齐与安全结论主要依赖内部评测与自设阈值；T/CCL 判定沿用 Gemini Argon 结果且未做完整关键能力评估；对齐审计只覆盖可言语化的显式推理，不能排除隐蔽意图；报告仅高层概述防蒸馏机制。

[原文](https://storage.googleapis.com/deepmind-media/gemini/gemini_titanium_safety_report.pdf)
