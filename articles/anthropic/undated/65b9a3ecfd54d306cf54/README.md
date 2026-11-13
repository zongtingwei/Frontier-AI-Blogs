# Gambit Robotics 用 Claude 构建实时烹饪助手

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 Gambit Robotics 将 Claude 与 RGB 摄像头、热成像及语音硬件结合，把食谱转成跨炉灶的行动时间线，并随现场状态、食材替换和用户进度调整指导。公司自报食谱解析成功率约 97% 以上，90% 的代码由 Claude Code 编写，接入后数日即完成可运行原型。其近期定位是辅助人做饭，全自动烹饪仍属长期愿景。

### 用途

为实时硬件助手设计提供参考，包括保持整段任务上下文、融合传感信息、动态修改计划，以及不确定时暂停或询问。

### 证据与限制

解析率、代码占比与开发速度为企业自报，未交代测试样本和完整判定标准；原型反馈不能证明任意食谱适用，也不构成厨房安全保障。

[原文](https://claude.com/customers/gambit)
