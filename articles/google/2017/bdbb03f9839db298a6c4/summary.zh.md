---
article_id: bdbb03f9839db298a6c4
source_content_hash: 4836805fadba845c5c269a3ade5a81870cb446346acd525f0dddbdc58a4d5008
generated_at: '2026-11-16T12:53:15+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 4836805fadba845c5c26
source_anchor: DLP analyzes the files in your organization’s Team Drives for sensitive
  content
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:14+00:00'
  source_content_hash: 4836805fadba845c5c269a3ade5a81870cb446346acd525f0dddbdc58a4d5008
  reading_scope: full_text
---

# Team Drives 支持数据丢失防护

博客介绍 G Suite Enterprise 将 Data Loss Prevention（DLP）扩展到 Team Drives。DLP 会分析 Team Drives 中的文件，管理员可设置规则，在检测到敏感内容时限制成员向组织外共享；被规则标记的文件会让组织外用户失去访问权限。由于 Team Drives 由域拥有，域级 DLP 规则会生效，但分配给组织部门或群组的规则不会应用。

**阅读价值：**管理员可用规则检查共享盘中的敏感内容，并在外部共享场景中执行组织级数据保护政策。

**证据与限制：**功能当时仅适用于 G Suite Enterprise。Team Drives 不适用组织部门或群组级 DLP 规则，且被标记文件会直接取消组织外用户访问；博客没有提供检测准确率或误报数据。

[原文](https://workspaceupdates.googleblog.com/2017/08/data-loss-prevention-now-available-in.html)
