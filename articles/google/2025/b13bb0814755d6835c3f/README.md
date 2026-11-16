# Gmail 通过 COOP 限制跨站搜索攻击

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-10-20

博客介绍，Gmail 计划启用 Cross-Origin Opener Policy（COOP），隔离不可信来源，阻止攻击者获取 Gmail 窗口句柄，以防范依赖句柄的跨站搜索侧信道攻击，并增加缓存探测攻击难度。访问 Gmail 弹窗属性、调用其函数或读取 opener 的网站与扩展可能需要改码，改用扩展 API 或独立运行逻辑。执行计划从2026年1月20日开始，推出过程可能超过15天。

### 用途

帮助网站与浏览器扩展开发者排查 Gmail 窗口交互依赖，并规划使用 chrome.tabs 或消息传递 API 的兼容性修改。

### 证据与限制

管理员和终端用户无需操作，也没有对应设置。原文说明的是防护机制及迁移要求，未提供攻击成功率测量；对缓存探测描述为削弱攻击，并非完全消除。

[原文](https://workspaceupdates.googleblog.com/2025/10/protecting-gmail-users-from-xs-search.html)
