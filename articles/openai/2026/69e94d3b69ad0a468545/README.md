# 使用 Codex 与 ModRetro Chromatic 制作复古掌机游戏

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-09

文章以海狸筑巢游戏 Lodge Podge 为例，介绍当时如何通过 Codex 的 ModRetro Chromatic 插件生成并迭代 Game Boy Color 游戏。流程涵盖精灵动画、背景与碰撞地图、浏览器模拟器试玩、画面标注修改及按键序列测试，也可进入 GB Studio 手动编辑。文章进一步说明 C 与汇编开发选项，以及将编译后的 ROM 写入兼容卡带、在 Chromatic 实机运行的准备和安装步骤。

### 用途

提供从自然语言创意到可玩 ROM 的完整入门路线，并说明如何结合视觉编辑、逐帧检查和实机试玩来迭代游戏。

### 证据与限制

这是工具操作教程，未评估生成游戏的普遍质量或兼容性；实机部署需要兼容设备、可重写卡带及开发者模式，写入会覆盖原游戏且可能删除存档，安装器不负责备份。

[原文](https://developers.openai.com/blog/build-a-game-with-modretro-chromatic)
