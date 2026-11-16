---
article_id: defddf24bc17ba8d70d5
source_content_hash: f18246b74712a4b41706af847a384037f3a7e1ef8978923b88a0db27daebb942
generated_at: '2026-11-16T11:36:53+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f18246b74712a4b41706
source_anchor: This feature helps users identify potentially risky files and avoid
  phishing scams
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:36:53+00:00'
  source_content_hash: f18246b74712a4b41706af847a384037f3a7e1ef8978923b88a0db27daebb942
  reading_scope: full_text
---

# Google Workspace 为组织外部文件添加警示标记

博客介绍文件级组织外部警示：Google Docs、Sheets 和 Slides 文件由域外人员拥有或与其共享时，会显示“External”标记，并提供详情弹窗及举报外部所有者文件滥用的入口。该功能当时默认开启，管理员可在域和组织层级关闭；管理设置于2025年4月28日起推出，用户端显示计划5月5日开始，预计六周完成。

**阅读价值：**帮助用户在协作时识别文件的外部归属或共享情况，为判断敏感信息分享风险和可疑文件提供提示。

**证据与限制：**外部共享内容若有内部 Google Groups 获得访问权限，即使群组含外部成员也可能不显示标记；任何服务账号获得访问权限都会触发标记，包括内部服务账号。公告适用于所有 Workspace 和 Cloud Identity 客户，标记本身不能证明文件安全或恶意。

[原文](https://workspaceupdates.googleblog.com/2025/04/out-of-domain-file-warnings-for-drive-docs-sheets-slides-files.html)
