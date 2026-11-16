---
article_id: 09a326bb5fa3681f0b2c
source_content_hash: 515d15a682eacd1ae05273c7f4b468f71f41cdbcb2a777ee09dea603363421b6
generated_at: '2026-11-16T12:54:01+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 515d15a682eacd1ae052
source_anchor: With regular expressions, you can search for patterns of text, lists
  of words, and more
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:54:01+00:00'
  source_content_hash: 515d15a682eacd1ae05273c7f4b468f71f41cdbcb2a777ee09dea603363421b6
  reading_scope: full_text
---

# Google Docs 支持用正则表达式搜索

Google Docs 网页版新增正则表达式搜索，可按文本模式、词语列表等条件查找内容，而不只搜索单词或短语。博客以美国邮政编码为例，使用“[0-9]{5}(-[0-9]{4})?”匹配五位数字及可选的连字符和四位扩展码。用户需在“查找和替换”中输入表达式并勾选正则匹配。

**阅读价值：**适合在长文档中批量定位结构化文本，例如邮编、编号或符合特定格式的词语。

**证据与限制：**博客只说明 Docs 支持的正则搜索和示例，具体表达式兼容范围需以当时的帮助中心说明为准。

[原文](https://workspaceupdates.googleblog.com/2016/09/use-regular-expressions-to-search-in.html)
