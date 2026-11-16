---
article_id: cc59ec620a6d17ede369
source_content_hash: 71aa9f458ab555379d5042094071ce1200cebbe2f0a9de9a9500e3f0b5925aba
generated_at: '2026-11-16T11:52:36+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 71aa9f458ab555379d50
source_anchor: 'to: and from: won''t match files shared before March 2021'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:35+00:00'
  source_content_hash: 71aa9f458ab555379d5042094071ce1200cebbe2f0a9de9a9500e3f0b5925aba
  reading_scope: full_text
---

# Google Drive 搜索运算符变更影响 Google Vault 搜索结果

博客介绍为改善 Google Vault 文件搜索结果，Drive 搜索运算符 behavior 调整：2021 年 4 月 27 日起，to: 和 from: 不再匹配 2021 年 3 月前共享的文件，但更准确反映实际共享行为，并新增 sharedwith: 运算符。使用 to: 搜索的已存查询建议改为 sharedwith:，from: 改为 owner: 以保持原有行为。

**阅读价值：**管理员可在 2021-04-27 前通过 vault.google.com > Matters > Search > View Saved Queries 检查并更新已保存查询，避免搜索结果变化；未使用这些运算符的无需操作。

**证据与限制：**仅适用于 Business Plus、Enterprise Standard/Plus、Education Fundamentals/Plus、G Suite Business 及含 Vault 附加许可的客户，Essentials、Business Starter/Standard 和 G Suite Basic 不适用；不涉及最终用户。

[原文](https://workspaceupdates.googleblog.com/2021/03/changes-to-google-drive-search.html)
