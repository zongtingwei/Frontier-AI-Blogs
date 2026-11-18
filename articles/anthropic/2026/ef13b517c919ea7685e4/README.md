# 用 chaos loop 在发布前加固 Claude Docs 服务

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-17

博客介绍 Anthropic 在 2026 年 9 月 16 日发布 Claude Docs 前，让 Claude 在镜像生产的 staging 集群上持续运行约两周的混沌测试循环：压测、读遥测（Datadog MCP）、提出并部署修复。为让 Claude 信号清晰，服务用 Rust 编写并尽量减少依赖；一个 3 GB 内存的文档经三天迭代降到约 180 MB，所需 pod 从 500+ 降到约 50。发布后 6 天内创建超过 460 万文档，20 亿次请求仅 60 个服务器错误，9 月部署 629 次未回滚。

### 用途

提供了可复制的代理化混沌测试流程：接入遥测 MCP、写超载脚本并故意破坏组件、先声明技术不变量、不可逆变更需人工批准；并给出小团队场景约 $3,000–$10,000 两周成本的粗略估算。

### 证据与限制

数据为 Anthropic 自报，模型为内部研究模型（称约相当于 Claude Fable 5.2）；$3,000–$10,000 的成本估算未实际运行验证；作者未对比 Rust 与 Go；agent 循环的效果依赖大型发布规模与人工监督。

[原文](https://claude.dev/blog/chaos-loop-claude-docs-launch)
