---
article_id: 0354adfa0ff9923ff8f8
source_content_hash: e8c9978b7083bc8996356485ce4d1148dceb087b9fff3b6bc21e1d18137e77ea
generated_at: '2026-11-13T06:59:47+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 0952a2a203c274
source_anchor: The best way to do this is static content first, dynamic content last.
validation: schema, Chinese text, exact source anchor, source version
---

# 构建 Claude Code 的经验：围绕提示缓存设计智能体

文章总结 Claude Code 围绕前缀匹配缓存设计智能体的经验：静态系统提示与工具置前，项目及会话内容随后，动态消息置后，避免时间戳、工具顺序或定义变化破坏缓存。团队通过追加消息传递状态、保持工具定义稳定并延迟加载完整描述，以及让压缩请求复用父会话前缀来减少重复计算，并强调监控命中率、预留压缩空间和注意跨模型缓存不能复用。

**阅读价值：**适合排查长会话智能体的成本与延迟问题，可直接参考提示排序、工具管理、模型切换和上下文压缩的设计方式。

**证据与限制：**这是 Claude Code 与相关 API 的工程经验，文中未给出统一测试条件下的成本或延迟对照；换模型是否更贵取决于已有上下文及缓存情况，不能据示例一概而论。

[原文](https://claude.dev/blog/lessons-from-building-claude-code-prompt-caching-is-everything)
