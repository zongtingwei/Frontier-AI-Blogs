# 浏览器工具支持直接读取网页并操作

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-19

博客介绍，`browser_toolset_20260801` 面向只需网页能力的代理，可直接读取页面，不必依赖整个桌面的截图。该客户端工具集在应用托管的浏览器视口内读取无障碍树、元素、表单和标签页，并在截图点击之外支持元素引用、表单输入、标签页管理、下载报告及可选文件上传；Anthropic 不执行浏览器操作。

### 用途

适合把网页读取和交互集成进自有应用，同时让浏览器及操作留在应用运行环境中。

### 证据与限制

该工具集面向网页场景，需要应用自行托管浏览器；文件上传为可选启用功能。

[原文](https://claude.com/changelog/browser-use-tool)
