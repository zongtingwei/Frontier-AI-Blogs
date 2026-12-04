# Claude Desktop 浏览器支持按站点授权访问本地网络

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-29

博客介绍，Claude Desktop 内置浏览器当时新增本地网络访问授权。HTTPS 站点首次尝试连接电脑上的应用或网络中的设备时，由用户决定是否允许；选择会保存在浏览器菜单中该站点的“Local network access”设置里。第三方部署的管理员可用 builtinBrowserBlockedDomains 阻止访问设备。

### 用途

用户可按站点控制网页能否连接本机应用或局域网设备，并在需要时调整已保存的选择；管理员可在第三方部署中设置域名限制。

### 证据与限制

授权流程针对 HTTPS 站点。第三方部署的管理员限制可阻止设备访问，但不能阻止本地应用访问。

[原文](https://claude.com/changelog/desktop-local-network)
