---
article_id: 84ce37351d840da80413
source_content_hash: 53a6efac87719aef7ce7dd31ce98f9bb945e235b707c68e48952b3f60602f132
generated_at: '2026-12-04T12:16:43+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 53a6efac87719aef7ce7
source_anchor: This client toolset works inside the viewport of a browser your application
  hosts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:43+00:00'
  source_content_hash: 53a6efac87719aef7ce7dd31ce98f9bb945e235b707c68e48952b3f60602f132
  reading_scope: full_text
---

# 浏览器工具支持直接读取网页并操作

博客介绍，`browser_toolset_20260801` 面向只需网页能力的代理，可直接读取页面，不必依赖整个桌面的截图。该客户端工具集在应用托管的浏览器视口内读取无障碍树、元素、表单和标签页，并在截图点击之外支持元素引用、表单输入、标签页管理、下载报告及可选文件上传；Anthropic 不执行浏览器操作。

**阅读价值：**适合把网页读取和交互集成进自有应用，同时让浏览器及操作留在应用运行环境中。

**证据与限制：**该工具集面向网页场景，需要应用自行托管浏览器；文件上传为可选启用功能。

[原文](https://claude.com/changelog/browser-use-tool)
