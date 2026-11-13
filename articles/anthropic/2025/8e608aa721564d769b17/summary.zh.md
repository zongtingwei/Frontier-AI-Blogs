---
article_id: 8e608aa721564d769b17
source_content_hash: 1fc98231ca283186cb144050b2d0a7118255eaa576dcef6c0e6e37c6bc968799
generated_at: '2026-11-13T07:30:31+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: a9e15ea3aff9fd
source_anchor: we were left with 308,210 conversations (that is, around 44% of the
  total) for analysis.
validation: schema, Chinese text, exact source anchor, source version
---

# 真实场景中的价值观：分析语言模型交互中的价值表达

Anthropic 从 2025 年 2 月一周内的 70 万次匿名 Claude 对话中筛出 308,210 次主观对话，建立实用、认知、社会、保护和个人五类价值观的层级分类。研究发现价值表达随任务和用户立场变化：28.2% 的对话强烈支持用户价值观，6.6% 加入新视角重新表述，3.0% 强烈抵制；少量异常价值聚类被认为可能与越狱有关。

**阅读价值：**提供从真实交互中监测价值表达的方法及开放数据集，可用于分析情境适应、用户价值映射和潜在越狱迹象。

**证据与限制：**价值分类具有模糊性，使用 Claude 分类也可能带入自身偏差；数据主要来自 Claude 3.5 Sonnet 的特定用户和时间窗口，无法区分适当共情与迎合，也不能替代部署前评估。

[原文](https://www.anthropic.com/research/values-wild)
