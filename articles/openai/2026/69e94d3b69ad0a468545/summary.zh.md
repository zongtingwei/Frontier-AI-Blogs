---
article_id: 69e94d3b69ad0a468545
source_content_hash: fad36f884b37f71fb41ffef3ed7a9a886403f29c1c75516f6b0fabb10d0e0ce8
generated_at: '2026-11-13T06:11:58+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1c6da7e66b0bd5
source_anchor: Writing the new ROM erases the game on that cartridge and can erase
  its saves.
validation: schema, Chinese text, exact source anchor, source version
---

# 使用 Codex 与 ModRetro Chromatic 制作复古掌机游戏

文章以海狸筑巢游戏 Lodge Podge 为例，介绍当时如何通过 Codex 的 ModRetro Chromatic 插件生成并迭代 Game Boy Color 游戏。流程涵盖精灵动画、背景与碰撞地图、浏览器模拟器试玩、画面标注修改及按键序列测试，也可进入 GB Studio 手动编辑。文章进一步说明 C 与汇编开发选项，以及将编译后的 ROM 写入兼容卡带、在 Chromatic 实机运行的准备和安装步骤。

**阅读价值：**提供从自然语言创意到可玩 ROM 的完整入门路线，并说明如何结合视觉编辑、逐帧检查和实机试玩来迭代游戏。

**证据与限制：**这是工具操作教程，未评估生成游戏的普遍质量或兼容性；实机部署需要兼容设备、可重写卡带及开发者模式，写入会覆盖原游戏且可能删除存档，安装器不负责备份。

[原文](https://developers.openai.com/blog/build-a-game-with-modretro-chromatic)
