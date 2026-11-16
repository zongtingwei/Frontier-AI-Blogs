---
article_id: 296289f7b4de10012795
source_content_hash: 31768ab63be3d3e151f34e352c50e3ce7b47dd5997dac305cab4c76883e1e2a6
generated_at: '2026-11-16T11:31:42+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 31768ab63be3d3e151f3
source_anchor: This process ensures confidential content is wrapped with customer-managed
  keys before it's imported into Google Workspace.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:42+00:00'
  source_content_hash: 31768ab63be3d3e151f34e352c50e3ce7b47dd5997dac305cab4c76883e1e2a6
  reading_scope: full_text
---

# Drive API 客户端加密批量导入正式发布

博客宣布，通过Drive API进行客户端加密批量导入的功能从测试版转为正式发布，支持将云端及本地来源的敏感文件迁入Google Workspace。内容在导入前使用客户管理的密钥加密，旨在让迁移及文档生命周期保持客户端加密模式；官方提供可按需求修改的通用示例代码。当时功能默认开启，但仍需管理员或授权用户调用API，Drive没有对应的终端用户设置。

**阅读价值：**可作为迁出旧有第三方存储的技术参考，帮助设计先加密再导入的批量文件迁移流程。

**证据与限制：**适用于使用客户端加密的Enterprise Plus、Education Standard/Plus及Frontline Plus客户。原文未提供迁移吞吐量、文件兼容性或实际部署效果的测试数据。

[原文](https://workspaceupdates.googleblog.com/2026/05/now-generally-available-bulk-import-using-client-side-encryption-and-the-Drive-API.html)
