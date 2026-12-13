---
article_id: c38bc920b02dabcf7175
source_content_hash: f9916262ee22dad0a1f7951827fc53f831f54886d13b2608047749df771dbec3
generated_at: '2026-12-13T12:34:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f9916262ee22dad0a1f7
source_anchor: I would spend around 5 hours per day manually responding to inbound
  interest
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:24+00:00'
  source_content_hash: f9916262ee22dad0a1f7951827fc53f831f54886d13b2608047749df771dbec3
  reading_scope: full_text
---

# Anthropic 商务拓展团队用 Claude 规模化处理销售线索的经验分享

Anthropic 商务拓展代表 John Albert 介绍团队如何用 Claude 的 skills 和定时任务处理销售工作：基于常见问题知识库的收件箱 skill 每小时扫描邮件并起草回复， overnight 定时任务连接 Salesforce、Apollo、Common Room、Gong 等工具对上百个账户做调研并生成简报与评分，另有会议缺席提醒、新线索首触草稿、Salesforce 机会阶段更新建议、Gong 通话记录评分卡等 skill，以及一次性数据分析提示词。所有外发邮件仍由人工审阅修改后发送。

**阅读价值：**展示销售开发场景下构建 Claude 工作流的具体做法：先建知识库、给团队工作示例、每封邮件保留人工把关、团队共享 skill、把纠正反馈写回 skill 等入门建议可直接参考。

**证据与限制：**内容为 Anthropic 官方博客中单一 BDR 的个人经验分享，属自述效果，未提供量化效率对比数据；文中 UI 截图使用合成数据，不代表真实公司或个人；具体 skill 搭建方式与其团队内部工具栈绑定，照搬需自行适配。

[原文](https://claude.com/resources/articles/how-anthropics-business-development-team-uses-claude-to-run-inbound-and-outbound-at-scale)
