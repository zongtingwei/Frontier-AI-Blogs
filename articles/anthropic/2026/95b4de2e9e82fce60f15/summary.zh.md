---
article_id: 95b4de2e9e82fce60f15
source_content_hash: f556989e70dcca2050cb51fd85567e6f0a6d539a89e1d87a11fbaa7fdf1eef4c
generated_at: '2026-12-13T12:35:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f556989e70dcca2050cb
source_anchor: Claude Opus 4.6 discovered 22 vulnerabilities over the course of two
  weeks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:56+00:00'
  source_content_hash: f556989e70dcca2050cb51fd85567e6f0a6d539a89e1d87a11fbaa7fdf1eef4c
  reading_scope: full_text
---

# Anthropic与Mozilla合作：Claude Opus 4.6发现22个Firefox安全漏洞

博客介绍Anthropic与Mozilla的合作：Claude Opus 4.6在两周内发现Firefox 22个漏洞，其中Mozilla将14个评定为高严重性，并称这约占2025年Firefox已修复高严重性漏洞的近五分之一。团队先让模型复现历史CVE，再在当前版本（从JavaScript引擎扩展到其他模块）寻找新漏洞，共扫描近6000个C++文件、提交112份报告；多数修复随Firefox 148发布。博客还报告了漏洞利用实验：花约4000美元API费用、运行数百次，模型仅在两个案例中成功写出可用exploit，且仅在移除沙箱等安全机制的测试环境中有效。

**阅读价值：**了解LLM在真实大型代码库中挖掘漏洞的工作流程：task verifier自检、批量提交带最小测试用例、概念验证和候选补丁的报告方式，以及防御者与维护者协作分诊的实践，可参考用于自有项目的AI辅助安全审计和补丁验证流程设计。

**证据与限制：**数据为Anthropic与Mozilla自报；exploit仅在移除沙箱的测试环境有效，不能代表对实际浏览器的攻击能力；历史CVE复现结果可能受训练数据污染影响；漏洞发现与修复的时间范围、严重性评定均以该合作期间的官方报告为准。

[原文](https://www.anthropic.com/news/mozilla-firefox-security)
