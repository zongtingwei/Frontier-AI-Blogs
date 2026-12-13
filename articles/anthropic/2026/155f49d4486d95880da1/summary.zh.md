---
article_id: 155f49d4486d95880da1
source_content_hash: 8dec2a1b721bca790eda5191d7f032f581b3e065398a1d53f4ed17d725adef41
generated_at: '2026-12-13T12:33:46+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8dec2a1b721bca790eda
source_anchor: Opus 5.5 costs less per token than Opus 5.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:46+00:00'
  source_content_hash: 8dec2a1b721bca790eda5191d7f032f581b3e065398a1d53f4ed17d725adef41
  reading_scope: full_text
---

# Opus 5.5 任务成本解析：turn、缓存与effort如何决定花费

博客介绍Opus 5.5在Claude Code中单任务成本的构成：turn数、缓存读取、输出token（含thinking）和模型选择共同决定账单。Opus 5.5输入输出比Opus 5降20%、缓存读取降60%，官方估计典型工作负载整体约省40%。文章给出示例价格（输入$4/百万、输出$20/百万、缓存读$0.20/百万），并给出降本做法：默认medium effort、给模型验证手段、子代理用Sonnet/Haiku做检索、长会话保持缓存热、在合适节点用/compact和/clear。

**阅读价值：**可用于估算和优化Claude Code会话成本：了解缓存命中率、effort级别和上下文大小对费用的影响，用/usage核对实际用量，并按文中的effort阶梯和模型搭配策略调整配置。

**证据与限制：**文中token数与费用多为基于API标价的示例估算，非实测保证；40%节省是官方对典型工作负载的估计；prompt-audit的18%加9%降本结果来自一个44张工单的内部基准，作者注明仅作示例；企业日均$13、90%用户低于$30为当时官方文档数据，实际费用因代码库和用法而异。

[原文](https://claude.dev/blog/what-a-task-costs-on-opus-5-5)
