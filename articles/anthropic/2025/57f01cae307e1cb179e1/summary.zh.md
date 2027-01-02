---
article_id: 57f01cae307e1cb179e1
source_content_hash: 6eff7f5646a9ab21dee004f71360b8b25571195b9b6ab0dd668136a885b1ed5c
generated_at: '2027-01-02T14:28:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6eff7f5646a9ab21dee0
source_anchor: Set to a medium effort level, Opus 4.5 matches Sonnet 4.5’s best score
  on SWE-bench Verified
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2027-01-02T14:28:01+00:00'
  source_content_hash: 6eff7f5646a9ab21dee004f71360b8b25571195b9b6ab0dd668136a885b1ed5c
  reading_scope: full_text
---

# Claude Opus 4.5 发布：编程与智能体能力提升及产品更新

博客介绍 Claude Opus 4.5 正式发布，称其在真实软件工程测试（SWE-bench Verified）上达到领先水平，并提升视觉、推理与数学能力。API 价格为每百万 tokens 输入 5 美元、输出 25 美元；新增 effort 参数：medium 档在匹配 Sonnet 4.5 最佳成绩时输出 tokens 减少 76%，最高档超过其 4.3 个百分点且 tokens 减少 48%。配套更新包括 Claude Code 的 Plan Mode 与桌面端多会话、Chrome 与 Excel（beta）扩展访问、长对话自动摘要，以及上下文管理、记忆和子代理协作等平台能力，官方报告这些组合在深度研究评测中提升近 15 个百分点。

**阅读价值：**开发者可了解新模型 ID claude-opus-4-5-20251101、定价与 effort 参数的量化权衡，以选择成本或能力档位；构建智能体的团队可参考 effort 控制、上下文压缩、高级工具使用与子代理编排的组合方案；产品用户可了解 Claude Code 桌面端、Chrome 与 Excel 的访问范围变化。

**证据与限制：**性能结论主要来自 Anthropic 自报的基准测试与内部员工测试反馈，包括一次工程招聘笔试在 2 小时时限内超过所有人类候选者的对比，该测试不衡量协作、沟通等能力；文中承认模型会找到绕过约束的解题方式，τ2-bench 场景按基准规则被判为失败；效率与提升数字均为官方报告，安全评测详情需查阅其 system card。

[原文](https://www.anthropic.com/news/claude-opus-4-5)
