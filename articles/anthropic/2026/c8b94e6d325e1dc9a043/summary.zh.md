---
article_id: c8b94e6d325e1dc9a043
source_content_hash: 2ef8533a1a2bc849a3c15115988ec3c325cf6118233002524bd49bf0dac4bf03
generated_at: '2026-12-13T12:34:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2ef8533a1a2bc849a3c1
source_anchor: As of the publication date, a cached token on Opus 5.5 costs a fifth
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:00+00:00'
  source_content_hash: 2ef8533a1a2bc849a3c15115988ec3c325cf6118233002524bd49bf0dac4bf03
  reading_scope: full_text
---

# Claude Opus 5.5：针对长上下文编码会话的成本优化说明

博客介绍 Claude Opus 5.5 针对当前编码会话更长、上下文更重的趋势做的成本优化：按 token 计费时输入输出降价 20%，缓存读取降价 60%，官方估算典型工作负载比 Opus 5 约省 40%。文中引用 2026 年 3 月至 9 月的 Claude Code 聚合数据：每次请求上下文增长 2.6 倍、输入输出 token 比从 189:1 升至 324:1、缓存未命中率降低超 50%，并说明 Claude Code 通过避免中途切换模型、按需加载工具等改动保护缓存。

**阅读价值：**帮助按 token 计费的开发者和团队理解 Opus 5.5 的定价结构，用 /usage 检查缓存读取占比，并通过会话开始时选定模型、离开前压缩上下文、设置一小时缓存生命周期等做法降低长会话成本。

**证据与限制：**成本与用量数据为官方报告的自报估算，实际节省因任务类型而异：简单机械任务轮数不变，节省主要来自降价本身；开放式长任务差距更大，博客建议用户自行测量。缓存价格对比基于发布日期的竞品比较。

[原文](https://claude.com/resources/articles/claude-opus-5-5-built-for-coding-sessions-that-use-more-context)
