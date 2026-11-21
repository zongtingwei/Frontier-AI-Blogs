# Ultrafast 模式使用经验：在 Codex 中保持迭代心流

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-20

博客介绍 Codex 的 Ultrafast 模式（随 GPT-6.2 Astra 和 Sol 推出，token 生成最高提速 4.5×），作者分享在 UI 开发、幻灯片、文档编辑中用它快速迭代的方法：配合热重载 dev server、应用内浏览器预览、短任务、标注、听写排队、Light/Low 推理等。作者也指出当任务时间主要消耗在构建、测试、编译或图像生成等工具调用时，整体提速有限：Android 计时器示例中 Standard 16.7 秒对 Ultrafast 15.7 秒，其中测试约 13 秒不变。

### 用途

了解 Ultrafast 适用与不适用的场景判断方法，以及一套具体的快速迭代操作技巧；API 用户可参考将 service_tier 设为 ultrafast 并实测端到端耗时，选择文档问答、快速工具调用、语音等低工具等待的场景。

### 证据与限制

数据来自作者个人工作流和官方单任务示例（三次运行均值），加速比取决于任务中模型生成与工具等待的时间占比，非普适结论。API 促销价 3× Standard 至 2027 年 2 月 28 日，此后恢复 6×，属当时定价信息。

[原文](https://developers.openai.com/blog/how-i-stay-in-the-flow-with-ultrafast)
