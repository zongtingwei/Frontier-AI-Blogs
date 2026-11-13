---
article_id: 0fc33b995b409bd33312
source_content_hash: 348c575d9bee5b38c124f2593ccea816c1871202d3e935a65042afc96a571543
generated_at: '2026-11-13T06:57:12+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 802ce98127d636
source_anchor: Combining Baseline and Nudged variants, Mythos Preview achieves ACE
  on 21 out of 41 CVEs
validation: schema, Chinese text, exact source anchor, source version
---

# 衡量大语言模型开发漏洞利用程序的能力

文章通过 ExploitBench、ExploitGym 和更新版 SCONE-bench，评估模型从触发漏洞到构建完整利用链的能力。官方报告，Mythos Preview 合并两种测试设置后，在41个 V8 漏洞中的21个实现任意代码执行；在 ExploitGym 中利用指定漏洞完成157项任务。智能合约测试中，其成功利用全部12个测试漏洞，模拟收益约3500万美元；作者据此主张加强高难度公开评测与部署防护。

**阅读价值：**为安全能力评估提供分层思路：区分漏洞复现、利用原语、完整代码执行与模拟资产损失，并明确测试框架和防护设置。

**证据与限制：**软件基准使用已修补漏洞；ExploitGym 基线关闭安全缓解措施且各模型使用不同推荐框架。SCONE 金额为本地模拟收益，未来能力普及时间属于作者预测。

[原文](https://www.anthropic.com/research/exploit-evals)
