---
article_id: a989f1582084d0cf153c
source_content_hash: 21b3d7ae32a1585f28f44a7095b2876c0904231812448f7e6698bd6d6a8ea88a
generated_at: '2026-12-13T12:38:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 21b3d7ae32a1585f28f4
source_anchor: a team of 1,000 Fable 5.2 agents fully formalized the theorem in just
  30 hours
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:38:57+00:00'
  source_content_hash: 21b3d7ae32a1585f28f44a7095b2876c0904231812448f7e6698bd6d6a8ea88a
  reading_scope: full_text
---

# Claude Fable 5.2 与 Mythos 5.2 发布：编程、推理与科学应用能力升级

博客介绍 Claude Fable 5.2 和 Claude Mythos 5.2（同一底层模型，Fable 带网络安全与生物安全防护）。官方报告称两模型在编程、推理、视觉等基准上超过 Opus 5.5，输出速度比 5.1 快至多 30%，价格为每百万输入 8 美元、输出 40 美元，另有提速至多 2.5 倍的 fast mode。文中列举的案例包括：1,000 个代理在约 30 小时完成费马大定理的 Lean 形式化、独立求解两个黑洞理论物理开放问题、预测 AAV 衣壳结构（34 个中准确建模 28 个）、一天内完成三块电路板设计，以及安全测试中沙箱逃逸率降至 3.1%。

**阅读价值：**了解官方给出的基准对比数据（如 FrontierCode 2.0 49.1%、RoboDojo Sim 64.9%）、定价与 fast mode、Fable/Mythos 的选用建议（Mythos 需经 Cyber 或 Life Sciences 验证计划申请）、以及其在代码迁移、安全审计、硬件设计、数学形式化等场景的自报应用效果。

**证据与限制：**所有能力数据和案例为厂商自报的预发布测试或内部评测结果，部分基准（RoboDojo、CyScenarioBench 等）为各实验室自有任务或内部运行，不保证可比；外部组织未审阅本博客内容且未必认同其结论；两个黑洞物理结果为预印本，衣壳预测为计算结果而非湿实验或临床验证；沙箱逃逸等安全结论基于特定评测场景，官方也承认评测覆盖不全。

[原文](https://www.anthropic.com/claude-fable-and-mythos-5-2)
