---
article_id: aaef033dfabe2831ee14
source_content_hash: 87399196a6adbaa9160fceec5ba2450faef07782d550e00e3770ef8e6879bea1
generated_at: '2026-12-03T01:53:11+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 87399196a6adbaa9160f
source_anchor: we provide more information on the cybersecurity safeguards—specifically,
  the safety classifiers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:53:11+00:00'
  source_content_hash: 87399196a6adbaa9160fceec5ba2450faef07782d550e00e3770ef8e6879bea1
  reading_scope: full_text
---

# Claude Fable 5 网络安全防护分类详解与越狱严重性框架草案

博客介绍重新部署后的 Claude Fable 5 的网络安全防护措施：安全分类器按禁止使用、高风险双用途、低风险双用途、良性使用四类区分请求，禁止类包括勒索软件、恶意软件研发、防御规避等，并说明高风险漏洞发现按 uplift 原则处理。博客同时与 Glasswing 合作提出 Cyber Jailbreak Severity（CJS）分级框架草案，从能力增益、增益广度、武器化难易度、可发现性四个维度评分，得出 CJS-0 至 CJS-4 分级，并以 Log4Shell 假想示例说明严重性随时间基线变化。

**阅读价值：**了解 AI 模型网络安全双重用途的分级拦截逻辑与漏洞发现的 uplift 判定标准；CJS 框架可用于描述和沟通越狱风险的严重程度，欢迎通过邮箱反馈或经 HackerOne 项目提交越狱发现。

**证据与限制：**分类器行为与框架均为博客发布时的草案或当前设定，可能随反馈调整；CJS 分级依赖假设性示例演示，未经独立验证；博客内容为官方自述，实际拦截效果未在文中给出实测数据。

[原文](https://www.anthropic.com/news/fable-safeguards-jailbreak-framework)
