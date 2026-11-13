---
article_id: 3e26c8620dd7a58a8cff
source_content_hash: a0dc735102701fc7bd021c7e1a8271686931469ed4187c393da9d2719d0771a4
generated_at: '2026-11-13T07:06:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b1ac540a7f0c8d
source_anchor: So far, we've found and validated more than 500 high-severity vulnerabilities.
validation: schema, Chinese text, exact source anchor, source version
---

# 评估与缓解大语言模型发现零日漏洞的增长风险

Anthropic 报告使用 Claude Opus 4.6 在配备常规工具、没有专门任务框架的虚拟机中检查开源项目，已发现并验证超过 500 个高严重性漏洞。文章通过 GhostScript、OpenSC 和 CGIF 案例，展示模型利用提交历史、危险函数模式与算法推理发现并验证问题的方式。流程包含崩溃检查、去重、人工验证和补丁开发，同时介绍针对网络滥用的模型内部激活探针与干预措施。

**阅读价值：**为结合代码推理、传统漏洞工具和人工复核的防御流程提供参考，尤其有助于理解覆盖率之外的漏洞触发条件。

**证据与限制：**结果为官方报告，重点是较易验证的内存破坏漏洞；漏洞验证和补丁工作有人类研究员参与，不能解读为完全自动化，也未提供全面的发现率或误报率比较。

[原文](https://www.anthropic.com/research/zero-days)
