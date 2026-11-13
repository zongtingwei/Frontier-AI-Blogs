# 使用 Codex 执行长时程开发任务

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-02-23

文章记录一次从空仓库构建设计工具的实验：GPT-5.3-Codex 在 Extra High 推理设置下连续运行约25小时，使用约1300万 token，生成约3万行代码。作者将需求、里程碑、执行规范与状态写入持久化文档，并要求各阶段完成测试、检查和失败修复；最终实现画布编辑、协作、历史恢复及导出等功能，但成果尚未达到生产就绪水平。

### 用途

提供可复用的长任务组织方式：固定验收目标、拆分可验证里程碑、维护决策日志，并让自动化检查持续反馈给编码代理。

### 证据与限制

证据来自单次作者实验，没有对照组或跨项目成功率；运行时长、代码量和通过阶段检查不等于生产质量或普遍可靠性。

[原文](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex)
