---
article_id: 60e5719ddad5001df4ba
source_content_hash: c208a5b13d654c58b767cb0ae3a82fe6307eb232e7ad6f976c36329a5b4ee56a
generated_at: '2026-11-13T06:30:10+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1eca9ab88776f4
source_anchor: Under the hood, each thread is a Claude Code cloud session working
  on its own branch
validation: schema, Chinese text, exact source anchor, source version
---

# Projects 重新设计：从文件夹走向对话式协作

文章介绍 Claude Code 当时小范围测试的新版 Projects：用户设定目标并连接仓库或资料后，由协调器拆分任务、调度并行线程、审查输出并汇总结果，用户可持续介入。各线程在独立云端会话、分支和仓库副本中工作，通过共享记忆积累背景，资料库则保存文件与产物。文章同时说明多线程可能更快耗尽用量，重叠代码仍需按合并冲突处理。

**阅读价值：**为跨仓库迁移、并行性能优化和长期开发任务提供工作组织参考，也帮助评估共享上下文、线程隔离与人工审查的安排。

**证据与限制：**公告时仅面向符合条件的部分 Pro 和 Max 用户开放测试；本地运行及更广泛套餐支持属于后续计划，文中没有提供任务成功率或效率对照评测。

[原文](https://claude.com/resources/articles/projects-redesigned)
