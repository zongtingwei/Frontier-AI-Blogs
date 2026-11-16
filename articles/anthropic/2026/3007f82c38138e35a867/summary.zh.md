---
article_id: 3007f82c38138e35a867
source_content_hash: 80a536f4d4e1b3fdcc71b3c16562dd1a60183f9eab71a32624ab02aae21a545c
generated_at: '2026-11-16T06:29:27+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: 80a536f4d4e1b3fdcc71
source_anchor: A good eval also needs to measure both compliance with harmful requests
  and over-refusal of benign requests.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:29:27+00:00'
  source_content_hash: 80a536f4d4e1b3fdcc71b3c16562dd1a60183f9eab71a32624ab02aae21a545c
  reading_scope: full_text
---

# 如何构建可靠的 AI 安全评测

博客结合 Anthropic 的评测实践，建议先明确要测量的安全行为、区分观察性与因果性问题，并同时检查有害请求响应和正常请求的过度拒绝。其多轮评测由领域专家制定场景，独立模型模拟用户，评分模型按风险专属规则审核整段对话，任一轮不当即判失败。文章强调用人工标注校准评分器、预注册分析方案并报告不确定性；官方案例中，两模型的适当响应率虽为98%和94%，差异却未达统计显著，不能据此判断优劣。

**阅读价值：**可用于设计安全评测流程：以多轮场景检验逐步升级的风险，核对评分器与人工判断的一致性，并记录部署配置、分类结果和置信区间，支持回归检查与结果复现。

**证据与限制：**建议主要来自官方实践及系统卡案例，并非对所有方法有效性的独立验证。模拟用户比真实用户简单，结果受场景覆盖、评分器和运行配置影响；观察性分数差异不能直接证明干预效果，也不等于真实世界伤害已经减少。

[原文](https://www.anthropic.com/research/building-strong-safety-evaluations)
