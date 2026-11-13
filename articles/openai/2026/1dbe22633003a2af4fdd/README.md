# 提升 COBOL、OCaml、Fortran 和 Visual Basic 等低资源语言的编程能力

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-19

文章介绍衡量多语言软件构建与行为保真迁移的两项评测：MultiLangBench 要求模型用20种语言构建兼容 SQLite 的数据库引擎，另一项要求将 COBOL 程序迁移至其他语言。官方报告，GPT‑6 Astra 的多语言平均测试通过率为87.4%；GPT‑6.1 Sol 的 COBOL 迁移准确率在低推理强度下为86.6%，更高强度下为97.9%，并报告了部分配置的成本下降。

### 用途

为遗留系统维护提供评测思路：通过共享接口比较不同语言实现，并以隐藏测试检查迁移后的可观察输出是否逐字节一致。

### 证据与限制

这些是特定官方评测的结果，测试通过率和成本不能直接推广至生产系统；真实迁移仍需专家审查，并验证业务规则、依赖及未覆盖的行为。

[原文](https://openai.com/index/low-resource-programming-languages)
