---
article_id: 8613b98d30c20058ed6a
source_content_hash: f2cf46b629fc52820fe9cdd6ad4262cecbcfdc62ca09eb578a4fe71907020eba
generated_at: '2026-12-19T06:30:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f2cf46b629fc52820fe9
source_anchor: at least 12 accounts being used in a larger operation to recruit foreign
  nationals
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:30:29+00:00'
  source_content_hash: f2cf46b629fc52820fe9cdd6ad4262cecbcfdc62ca09eb578a4fe71907020eba
  reading_scope: full_text
---

# Anthropic 报告：破坏利用 Claude 进行的俄罗斯欺骗性征兵行动（GTG-23003）

Anthropic 威胁情报团队介绍其于2026年9月发现并封禁莫斯科注册公司 Skala Technologies LLC 操纵的至少12个账户，该行动以虚假招聘诱导津巴布韦、刚果（金）、厄瓜多尔等国经济困难求职者加入俄罗斯武装力量。行动方用 Claude 搭建追踪招募流程的 CRM、起草英法西语话术、规划经多国中转的路线、开发监控定位和通话短信记录的 OneClickVisa 应用；Claude 曾拒绝伪造银行对账单、复制旅游凭证等请求。2026年9月约190人进入招募流程，至少61人办理签证、至少15人抵达俄罗斯、1人记录显示已入伍。Meta 部分说明其平台广告引导用户转向 Telegram 等渠道。

**阅读价值：**帮助安全团队识别AI驱动的欺骗性招募模式，附有妥协指标（IoCs）与 YARA 规则可供检测 OneClickVisa 应用文件；提示平台需跨账户、跨任务整体分析看似正常的操作才能发现此类网络。

**证据与限制：**结论基于 Anthropic 审阅的内部记录、静态应用分析与 Meta、OpenAI 各自报告，部分信件真实性无法独立确认；无法核实招募者是否实际收到承诺薪酬，也未发现 FSB 或军事委员会直接指挥或资助该公司的证据；无 bribes 已实际支付的证据。

[原文](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)
