---
article_id: fbaa86a829ad59fd10c5
source_content_hash: c62364777c86246e26c03605561330bd5975cc6930b2363cc0b41919b778e984
generated_at: '2026-11-13T06:14:34+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 3156a06da0659d
source_anchor: A candidate finding is not the same as a validated vulnerability.
validation: schema, Chinese text, exact source anchor, source version
---

# 减少近千条获取root权限的路径

文章介绍Linux内核漏洞发现、动态验证、利用评估和补丁生成流水线，最终由人工研究者审查并报告。官方报告一次运行分析2308项候选发现，复现1724个漏洞，并按不同补丁去重得到948个本地提权漏洞，API成本约121万美元。文章强调验证实际利用路径、对最新代码重新核查，以及迭代补丁生成流程，避免把取得root权限或阻止单个PoC直接视为任务完成。

**阅读价值：**提供从候选发现到可复现证据、严重性排序和人工审查的完整方法，并披露阶段成本，适合防御团队参考如何规划自动化审计与验证资源。

**证据与限制：**结果限于所用模型、内核版本和测试配置，候选补丁不等于全部上游合并。奖金估值是假设计算，并非实际收益；kernelCTF改编环境还移除了一项不兼容缓解措施。

[原文](https://openai.com/index/a-thousand-fewer-paths-to-root)
