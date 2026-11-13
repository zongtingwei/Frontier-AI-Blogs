---
article_id: e05814fb818cf860cebf
source_content_hash: 9189395aecb424db262b064f14bc30abff0df5c0bd801596c05d433aa9866294
generated_at: '2026-11-13T08:20:36+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1fa6e1f7e78b2c
source_anchor: Terrain generation runs in Web Workers so it can prepare geometry away
  from the thread
validation: schema, Chinese text, exact source anchor, source version
---

# 用 Astra 构建游戏

文章以太空探索游戏 Void Explorer 为主线，介绍作者在 Codex 中使用 Astra，将体验描述和概念图转化为程序化宇宙、连续着陆、可编辑飞船资产及浏览器测试的过程。实现结合多尺度坐标、分层地形、后台生成和状态观测，通过可重复场景排查视觉与性能问题；另以两款游戏展示水体模拟与玩法联动。作者持续负责试玩和审美判断，Astra 则承担代码调查、资产制作和测试迭代。

**阅读价值：**为复杂交互原型提供具体工作方法：先明确体验与视觉参考，再建立状态接口、可重复场景和真实操作测试，让修改具备可比较的证据。

**证据与限制：**属于作者项目案例，并非通用能力评测。性能数据来自软件渲染或受控模拟，不能等同于硬件帧率；地形采用高度场，不支持洞穴和悬挑。

[原文](https://developers.openai.com/blog/how-to-build-games-with-astra)
