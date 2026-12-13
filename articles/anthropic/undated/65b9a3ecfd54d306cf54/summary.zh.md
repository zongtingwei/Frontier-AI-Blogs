---
article_id: 65b9a3ecfd54d306cf54
source_content_hash: 14377248ab3775b759f2a0ed1195ada65602c49bcec219899393f89996da9025
generated_at: '2026-12-13T12:39:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 14377248ab3775b759f2
source_anchor: Achieves \~97%+ successful recipe parses across their pipeline
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:39:14+00:00'
  source_content_hash: 14377248ab3775b759f2a0ed1195ada65602c49bcec219899393f89996da9025
  reading_scope: full_text
---

# Gambit Robotics 用 Claude 打造实时烹饪助手设备

博客介绍 Gambit Robotics（2025年1月成立）基于 Claude 构建厨房辅助设备，结合 RGB 相机、热成像相机和语音，实时解析任意来源的食谱并按用户实际进度逐步指导烹饪。官方报告其食谱解析成功率约 97% 以上，Claude Code 编写了约 90% 的代码，集成 Claude 后数天内做出可用原型。选择 Claude 的原因是推理能力、长上下文、语气自然，以及比其他测试模型多遵守 10–15% 的提示规则。

**阅读价值：**了解如何将多模态模型用于实时物理场景：食谱解析、视觉与热数据监测、动态调整步骤计划，以及用 Claude Code 的多上下文窗口和 Plan mode 加速有状态复杂逻辑的开发。

**证据与限制：**数据来自 Anthropic 客户案例中 Gambit 的自报结果，成功率与代码比例未经独立验证；测试反馈基于约六个月的多个原型试用，属企业自述，非第三方评测。

[原文](https://claude.com/customers/gambit)
