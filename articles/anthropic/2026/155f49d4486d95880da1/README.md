# Opus 5.5 任务成本解析：turn、缓存与effort如何决定花费

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-25

博客介绍Opus 5.5在Claude Code中单任务成本的构成：turn数、缓存读取、输出token（含thinking）和模型选择共同决定账单。Opus 5.5输入输出比Opus 5降20%、缓存读取降60%，官方估计典型工作负载整体约省40%。文章给出示例价格（输入$4/百万、输出$20/百万、缓存读$0.20/百万），并给出降本做法：默认medium effort、给模型验证手段、子代理用Sonnet/Haiku做检索、长会话保持缓存热、在合适节点用/compact和/clear。

### 用途

可用于估算和优化Claude Code会话成本：了解缓存命中率、effort级别和上下文大小对费用的影响，用/usage核对实际用量，并按文中的effort阶梯和模型搭配策略调整配置。

### 证据与限制

文中token数与费用多为基于API标价的示例估算，非实测保证；40%节省是官方对典型工作负载的估计；prompt-audit的18%加9%降本结果来自一个44张工单的内部基准，作者注明仅作示例；企业日均$13、90%用户低于$30为当时官方文档数据，实际费用因代码库和用法而异。

[原文](https://claude.dev/blog/what-a-task-costs-on-opus-5-5)
