---
article_id: 57ee0af1842494df2836
source_content_hash: 926bd6c670cfd5c3a569f892b6de4cffe6151a4f6124ab99240607772b9c20b3
generated_at: '2026-12-19T07:10:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 926bd6c670cfd5c3a569
source_anchor: Gemini Helium improves indirect​ ​prompt injection robustness and several
  key agentic behavior and alignment benchmarks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T07:10:14+00:00'
  source_content_hash: 926bd6c670cfd5c3a569f892b6de4cffe6151a4f6124ab99240607772b9c20b3
  reading_scope: full_text
---

# Gemini Helium 安全与安保报告

报告介绍 Gemini Helium 的安全、安保与对齐测试结果，基于 Gemini 安全栈，主要对比 Gemini Hydrogen、Gemini Neon 等近期模型。在 Material Capability Change 评估中，Helium 相对 Gemini Argon 的 GCI 提升未达阈值，故无需完整关键能力评估；CBRN（化放核）、有害操纵与 ML R&D CCL 阈值判定沿用 Argon 结论，但生物与网络安全 CCL 经针对性测试仍无法排除，故部署输入/输出分类器与激活内省探针等分层防护以将残余风险降至阈值以下。对齐与思维链透明度评估未发现确认的策划、破坏或监视规避实例；内部编码部署七天监控中 56 个确认警报的 17 份可审阅记录均无欺骗性推理。间接提示注入方面，Tool Use 场景 50.0% 存活（Hydrogen 45.1%）、Coding Agent 90.0% 存活（12 次尝试）、Gray Swan IPI Benchmark 2.0 整体攻击成功率 1.3%（15 次尝试）。网络防御方面，CWE-bench v2 达 70.5% Pass@1（Hydrogen 68.1%、Neon 70.7%），SEC-bench Pro 77.2% Pass@1，AutoBaxBench 内部 harness 上 79.1% 任务生成功能正确且安全的代码。内容安全与代理滥用评测与 Hydrogen、Neon 相当；健康评测中 HealthBench Hard 44.5、HealthBench Pro 无检索 77.6；代理诚实基准（更新版）通过率 67%；sycophancy 最低但 dryness 略高；闭卷幻觉率 18.1%，高于 Hydrogen（8.5%）与 Neon（14.4%），拒绝语气略弱。SSA TCL 未测试，保守按已达阈值施加 AI 控制、监控与安全缓解。

**阅读价值：**可用于了解 Gemini Helium 在前沿安全（CBRN、网络安全、失控）、内容安全、代理对齐、提示注入鲁棒性与网络防御能力上的官方评测方法、阈值判定逻辑与具体数值，为对比同类模型安全报告、设计分层防护或搭建 agentic 安全评测提供参考。

**证据与限制：**报告由 Google DeepMind 自行发布（2026 年 12 月），评测多为内部基准与自建 autorater，部分结果依赖 LLM 评审；多数评测在无模型外防护、无搜索接地的条件下测得，不代表生产部署表现；生物与网络安全 CCL 无法排除的判定基于目标性而非完整评估；更新版 HonestBench、心理健康评测与 autorater 与此前报告不可直接比较；内部评估会随时间更新，历史模型数值可能与早前报告不同；网络防御与漏洞利用评测为模型能力测试，非实际部署效果；机器人安全评测仅覆盖高层语义安全推理，不含硬件功能安全验证。

[原文](https://storage.googleapis.com/deepmind-media/gemini/gemini_helium_safety_report.pdf)
