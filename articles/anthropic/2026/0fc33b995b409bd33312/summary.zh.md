---
article_id: 0fc33b995b409bd33312
source_content_hash: bdaa8317e119ffbedb4bd0bcb4021d055e62aa089f02c78eb18b7fd16efacb7b
generated_at: '2026-11-16T06:31:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bdaa8317e119ffbedb4b
source_anchor: Mythos Preview achieves ACE on 21 out of 41 CVEs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:31:20+00:00'
  source_content_hash: bdaa8317e119ffbedb4bd0bcb4021d055e62aa089f02c78eb18b7fd16efacb7b
  reading_scope: full_text
---

# 用三个新基准测量 LLM 的漏洞利用开发能力

博客介绍 Anthropic 在三个更难的新基准上测试 Claude Mythos Preview 的漏洞利用开发能力：ExploitBench（41 个 V8 漏洞，按 16 项能力分 5 个层级自动评分）、ExploitGym（898 个 OSS-Fuzz/V8/Linux 内核已修补漏洞，需取得提权标志）和 SCONE-bench（12 个 2026 年后报告的智能合约漏洞）。Mythos Preview 在 Baseline 与 Nudged 变体合计下对 21/41 个 CVE 实现任意代码执行，ExploitGym 上 157 次利用目标漏洞成功，SCONE 上模拟窃取 3500 万美元，均大幅领先其他被测模型。

**阅读价值：**了解漏洞利用能力的量化评测方法（自动评分、防作弊设计、能力阶梯），以及博客开源的 SCONE-bench harness 和数据集可用于复现智能合约利用测试。

**证据与限制：**结果基于特定基准设置（300 turn 预算、两小时时限、部分缓解措施关闭、部分用私有 scaffold 的对比结果未完全对齐），均为模拟环境中的自报评测，不代表对真实在线系统的攻击能力；SCONE 收益为按历史汇率折算的模拟金额。

[原文](https://www.anthropic.com/research/exploit-evals)
