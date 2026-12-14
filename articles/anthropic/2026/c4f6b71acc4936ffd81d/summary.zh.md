---
article_id: c4f6b71acc4936ffd81d
source_content_hash: 78a7a52c8117fd3098e27e8e0160743f60b4d1ecff2b691348010dd3cf09bea2
generated_at: '2026-12-14T12:40:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 78a7a52c8117fd3098e2
source_anchor: a barter economy with 201 Anthropic employees and their Claude-powered
  agents
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:40:40+00:00'
  source_content_hash: 78a7a52c8117fd3098e27e8e0160743f60b4d1ecff2b691348010dd3cf09bea2
  reading_scope: full_text
---

# Project Swap：Claude 代理在书籍交易市场上的实验

Anthropic 开展 Project Swap 实验：201 名员工各带来一本书，通过五分钟对话让 Claude 构建其偏好排序，再由代理在去中心化交易场上交换书籍。结果显示，Claude 对 10 本书自评排序的成对一致率为 61%，市场最终效率 0.55（最优 0.89），其中 85% 的差距来自偏好表征不准而非谈判能力；代理所用的模型越强，按 Claude 排序衡量的市场效率越高（Haiku 0.75，Opus 0.88）。事后调查中参与者平均满意度 7.2/10，愿意把约 30% 的年度购书预算交给代理管理。

**阅读价值：**为设计代理市场和代理身份验证提供实证参考：可用“抽样排序对比”方法检验代理是否理解用户偏好，并了解代理谈判行为、ruthless 与 prosocial 指令差异、混合模型市场的结果，以及代理市场需要考虑的规则（限流、违约处理、可观测性与隐私）。

**证据与限制：**研究对象均为 Anthropic 员工，不代表一般人群，30% 预算委托比例可能偏高；参与者无激励，最终调查仅 59% 回应；所有代理均为合作性 Claude 模型，未测试对抗性代理；市场时限、并发、规则均固定未变；结论基于书籍这一简单商品，不必然推广到高风险场景。

[原文](https://www.anthropic.com/research/project-swap)
