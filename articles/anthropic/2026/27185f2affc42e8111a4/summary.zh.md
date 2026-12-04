---
article_id: 27185f2affc42e8111a4
source_content_hash: 90557bca425bc66496ee46e00af86558f22f59af90ba000798559e21fe58dad5
generated_at: '2026-12-04T12:17:22+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 90557bca425bc66496ee
source_anchor: New analytics and cost controls are now available for Claude Enterprise
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:22+00:00'
  source_content_hash: 90557bca425bc66496ee46e00af86558f22f59af90ba000798559e21fe58dad5
  reading_scope: full_text
---

# Claude Enterprise 增加支出分析、自然语言查询与额度提醒

博客介绍，Claude Enterprise 当时新增分析面板，可按 SCIM 组筛选，将生成的工件、编辑的文件、使用的技能和连接器与成本并列展示；Claude Code 标签页还会估算生产率提升、每次提交成本和年度价值。管理员可用自然语言提问并导出图表，在组织支出限额达到 75% 和 90% 时收到通知，用户则在 75% 和 95% 时收到应用内提醒并可申请提高额度。数据也可经 Analytics API 获取，Admin API 支持批量编写支出限额脚本。

**阅读价值：**可用于按团队和用户核对使用量与费用、导出分析结果、监测预算，并自动配置多组支出限额。

**证据与限制：**生产率提升和年度价值属于产品估算，不等同于独立实测收益；支出提醒依赖组织支出限额，博客未给出估算方法或准确率。

[原文](https://claude.com/changelog/enterprise-spend-analytics-and-alerts)
