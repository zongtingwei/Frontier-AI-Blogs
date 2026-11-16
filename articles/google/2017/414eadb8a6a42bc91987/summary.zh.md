---
article_id: 414eadb8a6a42bc91987
source_content_hash: 6a3a5cf44ba63f62e283d73a5133fd8da831b7409568062c01024b13b6c8db86
generated_at: '2026-11-16T12:43:50+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6a3a5cf44ba63f62e283
source_anchor: custom rules override the default rule and, if multiple custom rules
  apply to a file, the longest rule wins
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:49+00:00'
  source_content_hash: 6a3a5cf44ba63f62e283d73a5133fd8da831b7409568062c01024b13b6c8db86
  reading_scope: full_text
---

# Google Vault 新增对 Drive、Team Drives 和 Google Groups 的完整支持

博客介绍 Vault 新增功能：管理员可为 My Drive 和当时新发布的 Team Drives 设置保留策略，覆盖 Google 及非 Google 文件，支持默认规则和按组织单元（OU）或 Team Drives 设置的自定义规则，自定义规则覆盖默认规则且最长规则优先；可对 Drive 和 Team Drives 文件设置法律保留（legal hold），保留优先于保留规则；可按指定时间点导出 Docs、Sheets、Slides、Drawings 文件的历史版本；Groups 内容也支持搜索、导出、保留策略和法律保留。

**阅读价值：**帮助企业管理员配置 Drive 和 Groups 的电子取证（eDiscovery）与合规存档策略，理解默认规则、自定义规则与法律保留的优先级关系及操作限制。

**证据与限制：**保留策略和法律保留当时不适用于 Apps Script；时间点导出不支持 Google Forms、Apps Script 和非 Google 文件类型；Drive 自定义保留规则不能用特定关键词限定。功能面向 G Suite Business、Enterprise、Education 版本及带 Vault 许可的 Basic 用户。

[原文](https://workspaceupdates.googleblog.com/2017/03/new-in-google-vault.html)
