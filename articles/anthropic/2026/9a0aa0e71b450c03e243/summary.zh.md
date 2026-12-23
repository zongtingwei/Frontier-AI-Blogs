---
article_id: 9a0aa0e71b450c03e243
source_content_hash: 7bbc3be8766f1af2530e7e4c42e14255768c2abf35b49a0516f86486ea69f7a5
generated_at: '2026-12-23T04:37:24+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7bbc3be8766f1af2530e
source_anchor: we use failures as one way to decide what needs a person
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T04:37:23+00:00'
  source_content_hash: 7bbc3be8766f1af2530e7e4c42e14255768c2abf35b49a0516f86486ea69f7a5
  reading_scope: full_text
---

# Claude Code 团队的验证方法：端到端、性质与差分测试

博客介绍 Claude Code 团队约 90% 代码由 Claude 编写和审查，验证循环让并行运行大量 agent 成为可能。文章详述三类值得投入的测试：端到端测试（难被欺骗、有明确的完成标准）、性质测试（用 fast-check、Hypothesis、proptest 等库生成数千输入检验不变量、幂等性和往返编码等性质）和差分测试（对迁移场景用随机输入或生产流量样本对比新旧系统输出）。团队实践包括：创建 verify skill 放在仓库 .claude/skills/ 文件夹让 Claude 提交前运行应用，用 39 项可靠性清单按 diff 触发器匹配 3 至 10 项检查，REVIEW.md 只从默认分支读取以防被修改，commit gate 分 off、observe、enforce 三种模式，以及用 revert 率、维护者拒绝数等指标定期审查审查者本身。

**阅读价值：**可直接借鉴三类测试的选用标准与落地细节：迁移用差分测试并规范化空白等无关因素；性质测试适用于规格与生产行为漂移的重写场景；失败三轮后引入人工，将重复失败转为 hook 或 CLAUDE.md 规则。适合搭建 agent 验证流水线的工程团队按文中的清单、REVIEW.md 和 commit gate 模式操作。

**证据与限制：**数据来自 Claude Code 团队内部实践与内部测试（如结构化文件生成中独立评分器最多提升 10 个任务成功点），为团队自报经验，非公开基准结果；文中链接的其他博客内容未在本文展开，具体工具配置需参考对应官方文档。

[原文](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification)
