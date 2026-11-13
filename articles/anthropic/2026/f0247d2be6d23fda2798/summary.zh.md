---
article_id: f0247d2be6d23fda2798
source_content_hash: 835b5b6c4b855b15d76f4c35216eaec9c1cef2ba68fd7a3afe737ed288f2efa8
generated_at: '2026-11-13T06:10:23+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: pilot
source_anchor: Dreaming gives Claude a way to test its notes against the original
  transcripts
validation: schema, Chinese text, exact source anchor, source version
---

# 智能体记忆的组成部分

文章将智能体跨会话记忆分为日志、记忆笔记、知识表示和注入上下文，介绍用离线整理过程 dreaming 回查记录、纠正错误并维护知识 wiki。数据库问答和游戏评测显示，记忆收益与模型筛选重要信息、验证规则的能力有关，固定记录规则有时会削弱表现。在内部文档评测中，wiki 配合搜索最高达到61%的评分标准覆盖率，单独搜索为53%；跨文档整合任务收益更明显，简单检索任务则未显示明确提升。

**阅读价值：**为设计长期运行的智能体提供架构和评测参考：保留可追溯日志、区分已验证规则与猜测、控制注入上下文规模，并按任务需求组织知识和避免并发写入覆盖。

**证据与限制：**证据来自特定基准、内部文档及游戏案例；游戏中的部分模型比较各仅观察一次运行，不能据此确认记忆设计的普遍因果效果。离线整理需要额外计算，也可能产生冗余、遗漏或错误，最佳更新频率和维护成本仍待探索。

[原文](https://www.anthropic.com/research/components-of-agent-memory)
