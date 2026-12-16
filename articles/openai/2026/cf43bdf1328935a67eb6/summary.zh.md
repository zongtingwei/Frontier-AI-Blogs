---
article_id: cf43bdf1328935a67eb6
source_content_hash: ac785da2bdb2138cb194ed28140f90d420a7960731059496d5778c20c2f8f955
generated_at: '2026-12-16T03:45:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ac785da2bdb2138cb194
source_anchor: The accuracy is super high and the cost is super low, which totally
  works
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:49+00:00'
  source_content_hash: ac785da2bdb2138cb194ed28140f90d420a7960731059496d5778c20c2f8f955
  reading_scope: full_text
---

# Ollive AI 用 Decisions API 与 Codex 监控 AI 代理合规

Ollive AI 正在为 AI 责任构建保险层，用 OpenAI 的 Decisions API 按行业规则、客户合同条款和代理限制逐条检查代理会话是否违规，例如医疗客服演示中代理未验证来电者身份就报出会员 ID。开发者可接入 Codex 定位违规环节、添加身份校验，并通过三次模拟通话验证修复效果。其团队介绍内部试点中该系统比客户自评结果准确率高 8%，Mohit Goyal 称其编码工作已转向 Codex。

**阅读价值：**了解如何将 Decisions API 用于逐条规则审计代理会话，以及用 Codex 定位违规、修复并做模拟回归测试，可参考其接入 Langfuse、Braintrust 记录代理行为的做法。

**证据与限制：**准确率与成本评价为 Ollive 自述；8% 准确率提升来自单一客户的试点对比，医疗场景为演示环境，未提供湿实验或临床验证。

[原文](https://openai.com/business/customer-stories/ollive-ai-decisions-api)
