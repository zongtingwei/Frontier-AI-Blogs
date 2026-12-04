---
article_id: 08b87afa6242f1c5d394
source_content_hash: 787876a561096ba14bff274284fba9fd1ddfdbd5d8367f77c04378ce0d1adfb5
generated_at: '2026-12-04T12:15:40+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 787876a561096ba14bff
source_anchor: The first time an HTTPS site tries to reach an app on your computer
  or a device
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:40+00:00'
  source_content_hash: 787876a561096ba14bff274284fba9fd1ddfdbd5d8367f77c04378ce0d1adfb5
  reading_scope: full_text
---

# Claude Desktop 浏览器支持按站点授权访问本地网络

博客介绍，Claude Desktop 内置浏览器当时新增本地网络访问授权。HTTPS 站点首次尝试连接电脑上的应用或网络中的设备时，由用户决定是否允许；选择会保存在浏览器菜单中该站点的“Local network access”设置里。第三方部署的管理员可用 builtinBrowserBlockedDomains 阻止访问设备。

**阅读价值：**用户可按站点控制网页能否连接本机应用或局域网设备，并在需要时调整已保存的选择；管理员可在第三方部署中设置域名限制。

**证据与限制：**授权流程针对 HTTPS 站点。第三方部署的管理员限制可阻止设备访问，但不能阻止本地应用访问。

[原文](https://claude.com/changelog/desktop-local-network)
