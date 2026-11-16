---
article_id: 043851c5ca8f7c92299d
source_content_hash: d69fe1d44558e000840453af1dc60fac65aec0895deb569cac0db51c76a9b0a9
generated_at: '2026-11-16T12:44:52+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: d69fe1d44558e0008404
source_anchor: Links to Drive folder and page URLs containing hash marks will continue
  to work indefinitely
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:51+00:00'
  source_content_hash: d69fe1d44558e000840453af1dc60fac65aec0895deb569cac0db51c76a9b0a9
  reading_scope: full_text
---

# Google Drive 文件夹与页面 URL 结构调整

博客宣布为提升整体性能，Google Drive 将从 hash 标记（#）改为使用 HTML5 History API，文件夹和页面 URL 不再包含 #，例如 /drive/#folders/ABC 变为 /drive/folders/ABC。含 # 的旧链接仍可无限期使用，但依赖解析 # 的脚本或使用旧式 URL 的 Chrome 扩展可能受影响。

**阅读价值：**管理员和开发者可据此排查解析 Drive URL 或依赖旧式 URL 的扩展是否需要修改。

**证据与限制：**为2015年变更说明，Rapid release 域已生效，Scheduled release 计划6月9日推出，旧链接兼容性表述以当时为准。

[原文](https://workspaceupdates.googleblog.com/2015/05/changes-to-drive-folder-and-page-url.html)
