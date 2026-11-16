---
article_id: b6ae768c43e42f99f53a
source_content_hash: 0c1a27dd5edca86e3cc128d12663154d09a9ba81de19297ab7fc01fc8b3eb9e3
generated_at: '2026-11-16T06:33:33+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: 0c1a27dd5edca86e3cc1
source_anchor: We regularly conduct targeted red-teaming to examine how our systems
  respond to prompts related to election issues.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:33:33+00:00'
  source_content_hash: 0c1a27dd5edca86e3cc128d12663154d09a9ba81de19297ab7fc01fc8b3eb9e3
  reading_scope: full_text
---

# Anthropic 为2024年美国选举采取的风险防范措施

博客介绍了 Anthropic 在2024年美国选举前的准备：政策禁止政治竞选、游说、选举虚假信息和投票干扰，并结合自动检测、人工审核及云平台协作处理滥用。团队通过外部专家参与的政策漏洞测试和自动评估，检查政治立场公平性、有害请求拒答及防范虚假信息的能力，据此调整控制措施。当时 Claude 对投票查询提供跳转 TurboVote 的选项，并在系统提示中注明知识截止日期，以应对模型无法提供实时选举信息的局限。

**阅读价值：**可为选举相关 AI 服务设计政策边界、滥用审核、风险评估和权威信息跳转流程提供参考；文中列出的评估维度可用于组织测试用例。

**证据与限制：**内容是官方对当时措施的说明，未提供量化评估结果或独立验证，不能据此判断实际降低了多少选举风险。原文承认无法预见所有使用方式，模型也不能可靠提供实时选举信息。

[原文](https://www.anthropic.com/news/us-elections-readiness)
