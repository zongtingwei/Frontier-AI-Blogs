---
article_id: 0817f4ca347754c5703b
source_content_hash: fc21c6bbcf2850c7efcbc082ea161564775fbd1e431b46280fb4abee86e9ec80
generated_at: '2026-12-13T12:35:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fc21c6bbcf2850c7efcb
source_anchor: we've traced these reports to three separate changes that affected
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:53+00:00'
  source_content_hash: fc21c6bbcf2850c7efcbc082ea161564775fbd1e431b46280fb4abee86e9ec80
  reading_scope: full_text
---

# Claude Code 质量问题回顾：Anthropic 复盘三项缺陷与修复措施

Anthropic 复盘用户反馈 Claude Code 响应变差的调查结果，确认三个独立变更：3月4日将默认推理努力从 high 降为 medium（4月7日回退）、3月26日缓存优化存在 bug 导致每轮清除历史思考记录（4月10日在 v2.1.101 修复）、4月16日系统提示词字数限制损害代码质量（4月20日回退）。三问题均已于4月20日（v2.1.116）解决，API 未受影响，公司于4月23日重置所有订阅者用量额度。

**阅读价值：**了解三个具体缺陷的技术细节：推理努力默认值权衡、clear_thinking_20251015 头部误用导致的记忆丢失、系统提示词单行指令引起约3%评测下降，以及 Anthropic 后续改进措施（扩大内部真实构建使用、加强系统提示词评测与审计、灰度发布等），对产品工程决策与回滚管理有参考价值。

**证据与限制：**为官方事后复盘，基于 Anthropic 自述的调查与评测结果（如3%下降来自内部 ablation 评测）；博客当时介绍的修复与改进措施，后续执行情况需另行核实；文中数据均出自官方报告，无独立第三方验证。

[原文](https://www.anthropic.com/research/april-23-postmortem)
