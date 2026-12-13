---
article_id: 5f38f7da2d8e299dcd0c
source_content_hash: 539dba7cebb59fd270fb80bbcbe5d363f82270d9328f58d86d69a7af5ca4c400
generated_at: '2026-12-13T12:33:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 539dba7cebb59fd270fb
source_anchor: run `/claude-api build-eval` to build an evaluation inside your codebase
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:42+00:00'
  source_content_hash: 539dba7cebb59fd270fb80bbcbe5d363f82270d9328f58d86d69a7af5ca4c400
  reading_scope: full_text
---

# 用 Claude 自动化评测设计与爬山优化：claude-api skill 的 build-eval 和 hillclimb 命令

博客介绍 claude-api skill 新增的两个命令：/claude-api build-eval 通过访谈用户、按生产转录、bug 报告、手写案例和代码库合成数据的顺序采样输入，并选择程序化校验或 LLM-as-judge 评分器；/claude-api hillclimb 随机划分 train/test 集，每轮提出一个改动，若 train 提升而 test 持平则判定过拟合并回滚。文中给出两个示例：内部客服基准（44 工单，30 搜索 14 保留）从 Opus 4.8 的 74.4% 准确率、4.6 美分/工单优化到最终保留集 90.5% 对 78.6%、约五分之一成本；claude-api skill 自身评测从 66% 提升到约 88%。

**阅读价值：**为构建 AI 应用评测集和避免过拟合的爬山优化提供了可操作的设计原则（任务贴近生产、frontier 有余量、低方差、人工判定难度），以及具体的命令用法和防过拟合措施（划分数据集、不粘贴失败内容、结构性隔离答案），可用于指导自己的评测与调优流程。

**证据与限制：**示例数字来自 Anthropic 内部基准和官方自报结果，博客未提供第三方复现；优化效果依赖具体任务和模型版本（如 Opus 4.8、Opus 5.5、Sonnet 5 的定价与表现属当时数据）；文章本身是产品/方法介绍，通用化效果需自行验证。

[原文](https://claude.dev/blog/automating-eval-design-and-hillclimbing)
