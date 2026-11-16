# Apps Script 新版 IDE Script Editor 功能补齐

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-04-13

新版 Google Apps Script IDE 增加四项功能，以接近旧版 IDE：Script Properties、Add-on Testing、Time Zone Setting 和 Rhino Debugging。新编辑器可创建、编辑和删除最多 50 个脚本属性，测试插件，设置脚本及执行时区，并在 V8 调试器中调试 Rhino 子程序；不兼容 V8 的代码会收到警告。

### 用途

适合 Apps Script 管理员和开发者迁移到新版 IDE 时继续使用脚本配置、插件测试、时区管理和旧版 Rhino 调试能力。

### 证据与限制

Rhino 调试是在 V8 调试器中的兼容支持，不表示代码已迁移到 V8；不兼容代码仍会警告。功能默认开启但采用渐进 rollout，博客没有提供调试覆盖范围或迁移成功率评测。

[原文](https://workspaceupdates.googleblog.com/2022/04/apps-script-integrated-development-enviornment-improvements.html)
