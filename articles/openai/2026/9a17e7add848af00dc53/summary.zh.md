---
article_id: 9a17e7add848af00dc53
source_content_hash: 365800eec2ca64ee62b76d2ccc9cf0cf9ed5e009fb84ce9631e2af6a1812956c
generated_at: '2026-11-13T07:05:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 18db2bb42b1b74
source_anchor: The most important technique was durable project memory. I wrote the
  spec, plan, constraints, and status
validation: schema, Chinese text, exact source anchor, source version
---

# 使用 Codex 执行长时程开发任务

文章记录一次从空仓库构建设计工具的实验：GPT-5.3-Codex 在 Extra High 推理设置下连续运行约25小时，使用约1300万 token，生成约3万行代码。作者将需求、里程碑、执行规范与状态写入持久化文档，并要求各阶段完成测试、检查和失败修复；最终实现画布编辑、协作、历史恢复及导出等功能，但成果尚未达到生产就绪水平。

**阅读价值：**提供可复用的长任务组织方式：固定验收目标、拆分可验证里程碑、维护决策日志，并让自动化检查持续反馈给编码代理。

**证据与限制：**证据来自单次作者实验，没有对照组或跨项目成功率；运行时长、代码量和通过阶段检查不等于生产质量或普遍可靠性。

[原文](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex)
