---
article_id: b0b0d8a03e09294cc39e
source_content_hash: b51623ccd790f9ee51a192d6708ea0940eaccbefc7672dfed3f069f36d939df8
generated_at: '2026-12-31T05:26:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b51623ccd790f9ee51a1
source_anchor: Mo ended up finding 4.6x as many labeled bugs as Claude Code’s best
  setup
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:26:07+00:00'
  source_content_hash: b51623ccd790f9ee51a192d6708ea0940eaccbefc7672dfed3f069f36d939df8
  reading_scope: full_text
---

# Momentic 用 GPT‑6.2 Sol 与 GPT‑6 Luna 构建自适应软件测试

博客介绍 Momentic 基于 GPT‑6.2 Sol 和 GPT‑6 Luna 构建自维护测试套件：工程师用自然语言描述目标，AI Action、失败分类和自动修复三类代理执行测试、诊断失败原因并随产品界面变化更新测试。其 AI QA 工程师 Mo 可对 web、移动和桌面应用做 bug bash，提交含复现步骤、日志和录屏的缺陷，并能将缺陷转为回归测试。官方数据显示 2026 年 9 月至 11 月测试了 120 万次 commit、运行超 360 万次测试；自建 QA Bench 上 Mo 找到的已标注缺陷为 Claude Code 最佳配置的 4.6 倍。

**阅读价值：**可了解意图驱动测试替代选择器脚本的具体做法、多子代理协作架构，以及 QA Bench 这类公开基准的评测设计（四个开源应用、相同时限、不看源码、人工标注打分），用于参考 AI 测试工具的选型与对比方法。

**证据与限制：**数据与 4.6 倍对比为 Momentic 官方自报及自建基准结果，仅覆盖四个开源应用和特定时限，未含第三方审计；产品功能为博客当时的描述，不保证当前可用。

[原文](https://openai.com/business/customer-stories/momentic)
