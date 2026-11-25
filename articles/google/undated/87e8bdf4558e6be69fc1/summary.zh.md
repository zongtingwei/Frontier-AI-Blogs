---
article_id: 87e8bdf4558e6be69fc1
source_content_hash: 3a05c563b489316f621882d7f884c23f453fed796b4b7b2944047521f2483cce
generated_at: '2026-11-25T01:23:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3a05c563b489316f6218
source_anchor: Gemini 4 Neon builds on the strong baseline of our Gemini 4 safety
  and security stack
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-25T01:23:28+00:00'
  source_content_hash: 3a05c563b489316f621882d7f884c23f453fed796b4b7b2944047521f2483cce
  reading_scope: full_text
---

# Gemini 4 Neon 安全与安保报告（2026年11月）

报告是 Gemini 4 Neon 的安全、安保与对齐测试结果。该模型在 Material Capability Change 评估中未相对 Gemini 4 Argon 出现实质性能力提升，因此沿用 Argon 的关键能力评估结论：不能排除 Cyber Uplift Level 1 CCL、生物信息 CBRN Uplift Level 1 CCL 和 Stealth and Situational Awareness TCL，但排除化学/放射/核 CBRN TCL 及 Harmful Manipulation 与 ML R&D CCL，并部署缓解措施将残余风险降至可接受水平。评测主要在无模型外防护、无搜索增强条件下测量模型内在行为，对比 Gemini 4 Hydrogen 与 Carbon：CBRN 对话约1,500例中违规率0.1%、良性拒绝率14%；对抗性越狱方面，静态网络基准 QSR 0.6%、OSR 20%，Gray Swan 自动攻击下网络基准 QSR 3.52%、OSR 48%，生物基准每查询成功率<1%；间接提示注入方面，通用工具使用在攻击者可见思维链的最坏情形下可抵抗150次自适应攻击中的86%，Gray Swan IPI 基准攻击成功率为0%。对齐方面，代理诚实基准通过率99.2%，代理错位率0.09%，AA-Omniscience Index 54.8 为受测 Gemini 中最高。网络防御能力包括 CWE-bench v2 端到端审计与修补 Pass@1 70.7%（Carbon 为67.3%）、SEC-bench Pro 90.5%、WebExploitBench v1.2 51.26%、AutoBaxBench 困难档76%。缓解体系包括训练期过滤与 SFT/RL、推理时分类器与内省探针、上线后监控与账号处置、AI 控制监控平台、Fairwind 可信访问计划及 RAND SL2+ 模型安保。

**阅读价值：**可用于了解 Gemini 4 Neon 发布时的前沿安全评估框架与 CCL/TCL 结论、分层缓解设计、对抗性鲁棒性和代理对齐评测方法，以及模型在网络防御任务上的基准成绩；其评测指标定义（QSR、OSR、Survival@N 等）和思维链透明度审计方法对同类安全评估有参考价值。

**证据与限制：**所有结果为发布时（2026年11月）官方自报，主要基于内部基准与作者设计的评测，部分外部结果（如 Gray Swan、CWE-bench、AutoBaxBench）依赖第三方基准方；多数评测未启用模型外防护与搜索增强，不代表生产部署表现；报告自述提示注入鲁棒性仍需持续改进，RAG 场景更多攻击尝试下仍可能被攻破；对齐与诚实性为自动化评分与人工抽样审计，无法穷尽所有失败模式；网络能力评测数字不构成对真实攻击场景的保证。

[原文](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_neon_safety_report.pdf)
