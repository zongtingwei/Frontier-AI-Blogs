---
article_id: 57ee0af1842494df2836
source_content_hash: 13ee43a6a0c85fcd2875dab5d814d87f9fd3b10880781363cc8617bcce58c2ec
generated_at: '2026-12-27T00:49:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 13ee43a6a0c85fcd2875
source_anchor: 'Gemini Helium improves indirect

  prompt injection robustness and several key agentic behavior and alignment benchmarks'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-27T00:49:36+00:00'
  source_content_hash: 13ee43a6a0c85fcd2875dab5d814d87f9fd3b10880781363cc8617bcce58c2ec
  reading_scope: full_text
---

# Gemini Helium 安全与安保报告（2026年12月）

报告是 Gemini Helium 模型的安全、安保与对齐测试总结，评测主要在不加模型外生产防护、无搜索接地的条件下测量模型内在行为，并与 Gemini Hydrogen、Neon、Argon、Carbon 等近期版本对比。前沿安全方面：MCC 评估显示 Helium 相对 Argon 无实质性能力提升，未达化学/放射/核 TCL、有害操纵与 ML R&D CCL，但在生物和网络安全领域经针对性评估无法排除达到 Uplift Level 1 CCL，因此部署分层防护；对齐与 CoT 透明度评估未发现确认的 scheming、破坏或监控规避，SSA TCL 未测试而按已达标保守施加 AI 控制与监控。防护层面采用模型训练（SFT、RL、蒸馏）、推理时分类器与内省探针、上线后监控与账号执法、AI 控制及 Fairwind 可信访问等纵深防御。关键结果包括：Gray Swan IPI Benchmark 2.0 上 15 次攻击的总体攻击成功率 1.3%；CWE-bench v2 上 Pass@1 70.5%（Hydrogen 68.1%）；CBRN 对话评测违规率 0.1%、良性拒绝率 19.7%；agentic misalignment 率 0.09%；sycophancy 最低但闭卷 AA-Omniscience 幻觉率 18.1% 高于两个对比模型。边界：评测集会随时间更新导致结果与既往报告不可直接比较；能力评估在无防护模型上进行，残余风险判断依赖官方评估体系。

**阅读价值：**可作为了解大型模型安全评估方法论的范例：包括 FSF 的 CCL/TCL 阈值判定流程、自适应提示注入红队测试（QSR/OSR、Survival@N 指标）、网络安全防御能力基准（SEC-bench Pro、WebExploitBench、AutoBaxBench）以及健康、心理健康、机器人安全等对齐评测设计，供安全研究者与政策制定者参考报告的评测维度和分层防护架构。

**证据与限制：**结果由 Google DeepMind 自报为主，部分基准由第三方（Gray Swan、Collinear AI）评估但测试环境与 harness 由厂商配置；CCL/TCL 判定基于内部 MCC 与 GCI 指标；防护效果评估的是提高攻击摩擦而非完全消除风险；闭卷幻觉率上升、拒绝语气略降为已知权衡；模型行为会随版本更新变化，报告数据不代表其他模型或其他时间的表现。

[原文](https://storage.googleapis.com/deepmind-media/gemini/gemini_helium_safety_report.pdf)
