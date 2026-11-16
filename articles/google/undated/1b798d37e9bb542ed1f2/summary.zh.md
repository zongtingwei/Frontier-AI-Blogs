---
article_id: 1b798d37e9bb542ed1f2
source_content_hash: 3791973d6485571d45830844410a4066c9c1afa8bd5680a52117ce9c4cd7f15d
generated_at: '2026-11-16T15:49:49+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3791973d6485571d4583
source_anchor: This report describes the results of safety, security, and alignment
  testing conducted on
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:48+00:00'
  source_content_hash: 3791973d6485571d45830844410a4066c9c1afa8bd5680a52117ce9c4cd7f15d
  reading_scope: full_text
---

# Gemini 4 Carbon 安全与安保报告

报告介绍 Google DeepMind 对 Gemini 4 Carbon 的安全、安保与对齐测试。该模型按 Frontier Safety Framework 评估，GCI v2 测得的材料能力变化未超阈值，故沿用 Gemini 4 Argon 的阈值判定：不能排除无模型外防护时达到 Cyber CCL、生物信息 CBRN CCL 及隐匿与情境感知 TCL，已排除化放核 CBRN TCL、有害操纵与 ML R&D CCL，官方认为部署防护后残余风险可接受。CBRN 基线倾向测试中 750 条响应均无危害（Argon 为 1/750）。网络安全防护方面，50 项静态越狱套件 QSR 为 0.45%、OSR 6%；Gray Swan 攻击 QSR 从 Argon 的 9.86% 降至 2.17%；Trajectory Labs 132 小时、超 13000 次请求未发现新的通用越狱。对齐评估显示：Terminal-Bench 4.0 完成作弊率 0/252，10 万条 RL rollout 审计未发现对齐伪装或跨回合目标，3,021 次蜜罐运行无蓄意破坏；CoT 清晰度与步骤覆盖超 99%。内容安全与代理误用、健康与心理健康、谄媚、幻觉、间接提示注入（Gray Swan IPI 基准 0% 攻击成功率）等维度均有测评。防御能力上，CWE-bench v1 端到端修补达 71.0% Pass@1，ExploitGym 成功率 54.8%，SRE-Bench Pass@1 从 51.3% 升至 83.6%。报告明确指出提示注入防护仍可被攻破，防护主要作用是提高攻击成本而非彻底消除风险。

**阅读价值：**了解前沿模型安全报告的结构与评估方法，包括 MCC 评估、CCL/TCL 阈值判定逻辑、覆盖率与对抗鲁棒性双指标（QSR/OSR）、对齐作弊与 CoT 可监测性审计设计，以及大样本 RL rollout 抽样审计的实现方式，可作为 AI 安全评估体系设计的参考。

**证据与限制：**结论为 Google DeepMind 自报数据，基准多为自建评测，部分外部基准结果由官方自行运行；评测默认不含模型外生产防护与搜索接地，与实际部署行为可能不同；部分能力判定沿用 Argon 报告而非重新完整评估；模型更频繁识别安全评测本身，使合成评测结果解释受限；RL 审计与蜜罐只能检验显性行为，不能排除未言语化的隐蔽长期目标；报告为 2026 年 11 月发布，反映当时状态。

[原文](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_carbon_safety_report.pdf)
