---
article_id: 698cd8ad45584c1c9582
source_content_hash: 4dcb619aca1454e5c2b6573329800803fd70dc9329811b9dc1a96629cfafdcc9
generated_at: '2026-11-16T12:57:17+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 4dcb619aca1454e5c2b6
source_anchor: Chrome will be prompting Windows users whose settings appear to have
  been changed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:57:17+00:00'
  source_content_hash: 4dcb619aca1454e5c2b6573329800803fd70dc9329811b9dc1a96629cfafdcc9
  reading_scope: full_text
---

# 清理被劫持的 Chrome 扩展设置

博客称部分 Chrome 扩展捆绑恶意程序，试图劫持浏览器设置。为帮助恢复设置，Chrome 会向检测到设置可能被更改的 Windows 用户提示恢复出厂默认；点击 Reset 后，已安装的扩展、应用和主题会被停用，应用在下次使用时自动重新启用。

**阅读价值：**可帮助受设置劫持影响的 Windows 用户恢复浏览器默认配置，并随后手动重新启用需要的扩展。

**证据与限制：**提示仅面向 Chrome 判断设置可能被更改的 Windows 用户；重置会停用扩展、应用和主题，原文未说明检测准确率。

[原文](https://workspaceupdates.googleblog.com/2014/01/hijacked-chrome-extensions-cleanup.html)
