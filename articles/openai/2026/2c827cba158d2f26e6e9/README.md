# OpenAI 宣称内部模型给出 Navier–Stokes 千禧年问题有限时间奇点解法

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-08

博客介绍 OpenAI 称其内部多智能体系统（约1万个并发 agent，2.7百万条消息）在约88小时内产出 Navier–Stokes 存在与光滑性问题的解析证明，认为三维不可压缩流体可从静止光滑状态在有限时间内形成奇点，并以约100个 agent 约50小时先解决了无外力的 Euler 方程正则性问题。证明经 GPT‑6 Astra 用 Lean 形式化验证（约17小时），官方声明不申请千禧年奖金，并说明与 Anthropic 的 Alpöge 与 Buckmaster 的并发工作（受迫 Euler 版本）相互独立。

### 用途

了解该文对证明思路（内旋拉伸的涡旋解、能量保持有限）、多智能体求解流程规模与 Lean 验证方式的官方表述，可作为 AI 辅助数学研究的案例参考。

### 证据与限制

全部结果为 OpenAI 自报，证明与 Lean 形式化尚未经独立同行评审确认；其内部模型能力描述来自官方报告，无法据此推断其后续公开模型的实际性能。

[原文](https://openai.com/index/navier-stokes-solution)
