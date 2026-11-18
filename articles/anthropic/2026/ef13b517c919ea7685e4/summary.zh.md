---
article_id: ef13b517c919ea7685e4
source_content_hash: 0b6a31ccbe2a028b6149ee05c69a1668bb388d92f193bcad71c1515fd5ce534d
generated_at: '2026-11-18T03:10:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0b6a31ccbe2a028b6149
source_anchor: Across 2 billion requests we saw only 60 server errors
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-18T03:10:34+00:00'
  source_content_hash: 0b6a31ccbe2a028b6149ee05c69a1668bb388d92f193bcad71c1515fd5ce534d
  reading_scope: full_text
---

# 用 chaos loop 在发布前加固 Claude Docs 服务

博客介绍 Anthropic 在 2026 年 9 月 16 日发布 Claude Docs 前，让 Claude 在镜像生产的 staging 集群上持续运行约两周的混沌测试循环：压测、读遥测（Datadog MCP）、提出并部署修复。为让 Claude 信号清晰，服务用 Rust 编写并尽量减少依赖；一个 3 GB 内存的文档经三天迭代降到约 180 MB，所需 pod 从 500+ 降到约 50。发布后 6 天内创建超过 460 万文档，20 亿次请求仅 60 个服务器错误，9 月部署 629 次未回滚。

**阅读价值：**提供了可复制的代理化混沌测试流程：接入遥测 MCP、写超载脚本并故意破坏组件、先声明技术不变量、不可逆变更需人工批准；并给出小团队场景约 $3,000–$10,000 两周成本的粗略估算。

**证据与限制：**数据为 Anthropic 自报，模型为内部研究模型（称约相当于 Claude Fable 5.2）；$3,000–$10,000 的成本估算未实际运行验证；作者未对比 Rust 与 Go；agent 循环的效果依赖大型发布规模与人工监督。

[原文](https://claude.dev/blog/chaos-loop-claude-docs-launch)
