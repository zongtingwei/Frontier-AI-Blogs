# Google Drive 文件夹与页面 URL 结构调整

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2015.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2015-05-13

博客宣布为提升整体性能，Google Drive 将从 hash 标记（#）改为使用 HTML5 History API，文件夹和页面 URL 不再包含 #，例如 /drive/#folders/ABC 变为 /drive/folders/ABC。含 # 的旧链接仍可无限期使用，但依赖解析 # 的脚本或使用旧式 URL 的 Chrome 扩展可能受影响。

### 用途

管理员和开发者可据此排查解析 Drive URL 或依赖旧式 URL 的扩展是否需要修改。

### 证据与限制

为2015年变更说明，Rapid release 域已生效，Scheduled release 计划6月9日推出，旧链接兼容性表述以当时为准。

[原文](https://workspaceupdates.googleblog.com/2015/05/changes-to-drive-folder-and-page-url.html)
