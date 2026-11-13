---
article_id: a8b8c31de898145e14c8
source_content_hash: d43539a3e409b39099c66ef684a8d2da79ab73f9090ef33a49c15523927123bf
generated_at: '2026-11-13T06:21:32+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 379a46e35c7a7f
source_anchor: The outer harness examines the trajectory when a task is left unfinished
validation: schema, Chinese text, exact source anchor, source version
---

# Third Moment Research 如何让一万个代理持续运行逾三十六小时

文章介绍 Third Moment Research 利用 GPT-6 系列和 Codex，支持一万个代理并发开展持续三十六至四十八小时的研究，并从行为记录中发现弱点、生成合成场景以改进代理。其量化研究环境使用外层框架处理未完成任务，以 Daybreak 测试环境逃逸风险。公司报告，一次缓存与内存布局优化将策略回测从约三小时缩短至三到五分钟，减少了代理轮询及上下文浪费。

**阅读价值：**为长时研究代理设计提供案例参考，包括任务环境封装、轨迹诊断、未完成任务处置，以及优先优化工具耗时来节约上下文。

**证据与限制：**并发规模、效率和研究改善主要为企业自报，缺少独立复现；历史回测和基线系统改进不等同于实盘盈利，扩大至数十万协作子代理仍属规划。

[原文](https://openai.com/index/third-moment-research)
