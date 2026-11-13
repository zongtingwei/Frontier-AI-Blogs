# 使用 mods 定制 Claude Code

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-01

文章介绍 Claude Code 当时推出的 mods：随插件分发的 TypeScript 函数，可修改提示、工具调用、权限请求及界面，并用于 CLI 和桌面应用。Mods 能在事件前后运行、替代或包裹事件，按加载顺序组合，也可替换已模块化的内置功能。团队可借此添加生产操作确认、审计和流水线状态展示，受管环境则通过优先加载的安全模块限制部分高风险覆盖行为。

### 用途

帮助开发者判断 hooks 之外的定制需求如何实现，并为企业设计插件加载顺序、审计及权限控制提供参考。

### 证据与限制

Mods 不在沙箱内运行，与 Claude Code 拥有相同机器访问权限；sec-default 的特定限制不能等同于对任意插件代码的全面隔离。

[原文](https://claude.com/resources/articles/claude-code-mods)
