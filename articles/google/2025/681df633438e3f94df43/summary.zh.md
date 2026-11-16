---
article_id: 681df633438e3f94df43
source_content_hash: 8ae0cc965a9c31e701aaccd17649a9eee576d30d4aa8158738d2840928366a10
generated_at: '2026-11-16T11:37:57+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 8ae0cc965a9c31e701aa
source_anchor: admins can use the information to better identify security risks, determine
  whether a false positive was returned
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:37:57+00:00'
  source_content_hash: 8ae0cc965a9c31e701aaccd17649a9eee576d30d4aa8158738d2840928366a10
  reading_scope: full_text
---

# Gmail 数据防泄漏支持查看敏感内容片段

博客宣布 Gmail 数据防泄漏（DLP）新增敏感内容片段：触发规则的邮件内容会记录在安全调查工具中，供管理员判断风险、核查误报并选择处理方式。日志详情可查看匹配内容及检测器信息，包括检测器 ID、匹配内容的起始字符位置和长度；存储设置位于管理控制台的数据保护设置中。功能于2025年3月18日起推出，预计1至3天可见。

**阅读价值：**为安全管理员调查具体 DLP 告警提供匹配证据，便于核对规则为何触发并决定后续处置。

**证据与限制：**查看片段需要“查看敏感内容”权限，只有超级管理员能隐藏或取消隐藏日志中的敏感数据；适用资格限于公告列出的版本与产品。原文没有报告误报率下降或泄漏事件减少的实测结果。

[原文](https://workspaceupdates.googleblog.com/2025/03/gmail-data-loss-prevention-sensitive-content-snippets.html)
