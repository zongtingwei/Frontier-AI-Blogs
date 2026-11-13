---
article_id: f1f7d4f8001b4288ac8c
source_content_hash: fe0055f737cac3181449cb5172a7233569a816389725c22d44871c5c91ed6a6c
generated_at: '2026-11-13T06:51:05+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 4fd75cadc36283
source_anchor: What we had been treating as one weird bug was actually *two* separate
  crash populations.
validation: schema, Chinese text, exact source anchor, source version
---

# 核心转储的流行病学分析：修复一个存在十八年的缺陷

文章复盘 Rockset 异常崩溃调查：团队借助 ChatGPT 编写脚本，批量分析过去一年的核心转储，将原以为同源的故障分成单台主机相关的栈指针异常和 GNU libunwind 异常展开竞态。后者在恢复栈指针后仍读取失效栈内数据，可能被信号处理覆盖。团队隔离问题主机、切换至 libgcc，并向上游提交复现程序与修复，强调高质量总体数据对故障归因的作用。

**阅读价值：**为难复现的底层故障提供可参考的排查路径：自动分类转储，按主机、时间和软件特征分群，再深入分析各类机制。

**证据与限制：**硬件寄存器损坏未能在受控压力测试中复现，依据主要是故障聚集及隔离后消失；竞态发生频率使用数量级估算，不能当作精确测量。

[原文](https://openai.com/index/core-dump-epidemiology-data-infrastructure-bug)
