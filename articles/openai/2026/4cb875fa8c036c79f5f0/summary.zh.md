---
article_id: 4cb875fa8c036c79f5f0
source_content_hash: d68fefb72f57882642b2590a5a2736a3f059a6aa2dbec1adbf2f9981deef5ef5
generated_at: '2026-12-18T01:55:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d68fefb72f57882642b2
source_anchor: 87% of NightFalcon findings were confirmed vulnerabilities that were
  fixed, with the remainder assessed as benign
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:55:07+00:00'
  source_content_hash: d68fefb72f57882642b2590a5a2736a3f059a6aa2dbec1adbf2f9981deef5ef5
  reading_scope: full_text
---

# Intuit 与 OpenAI 合作开发安全审查系统 NightFalcon

Intuit 与 OpenAI 合作构建 NightFalcon，一个基于 Daybreak Red 和 Daybreak Blue 所提供 OpenAI 模型的 AI 安全审查系统。它先以代码图谱映射应用的服务、数据与工作流，团队可提供策略和授权规则作为审查上下文；智能体据此沿业务工作流排查授权缺口、过度权限和缺失认证等问题；高严重度发现再经独立智能体进行对抗性审查。Intuit 报告其 87% 的发现被确认为漏洞并修复，最常见的是授权缺口（约3成）、过度权限（近2成）和缺失认证（约1/7）。

**阅读价值：**安全团队可参考其工作流设计（代码图谱、策略上下文、对抗性审查）来审查跨服务和代码库的复杂业务工作流中的授权类漏洞；NightFalcon 已开源，其他团队可在其方法上构建并贡献工作流示例、反馈和代码改进。

**证据与限制：**87% 修复率及发现类型比例均为 Intuit 自报数据，非独立评测；系统针对授权、权限与认证类依赖业务上下文的漏洞，不代表覆盖所有漏洞类型；效果在 Intuit 的应用环境中验证，其他团队复用时结果可能不同。

[原文](https://openai.com/business/customer-stories/intuit)
