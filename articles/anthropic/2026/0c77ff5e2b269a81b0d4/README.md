# 在真实电子设计任务中测试 Claude

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-09

文章报告，Claude Fable 5.2 在少量提示下完成扬声电话、语音助手中枢和掌上虚拟宠物的电路、PCB、外壳及固件设计，由 Diode 工程师制造出无需修改电路即可运行的原型。模型展现了布线调整、几何推理和制造约束处理能力；官方报告其内部 PCB Gym 得分为69%，公开 BenchCAD 2.1 得分为83.5%。

### 用途

为将模型用于电子原型开发提供具体案例，包括数据手册查阅、布局迭代、制造检查及机械与电气约束联动。

### 证据与限制

仅验证三个早期原型，实物制造与测试由工程师完成；尚未经过电气验证、天线调谐、热测试或认证，也未按量产设计，基准得分不能替代这些工程验证。

[原文](https://www.anthropic.com/research/claude-electronics-design)
