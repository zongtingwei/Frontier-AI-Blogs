---
article_id: ab3a958fbe3fa298b66f
source_content_hash: 7081e9397e7a6adf2fd31d960fbdd78aae0fb470a06a7da5f11c332d0ab2129b
generated_at: '2026-12-13T12:36:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7081e9397e7a6adf2fd3
source_anchor: In addition, since the original preview of the browser extension, we've
  implemented new safeguards that substantially improve safety across all Claude models.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:40+00:00'
  source_content_hash: 7081e9397e7a6adf2fd31d960fbdd78aae0fb470a06a7da5f11c332d0ab2129b
  reading_scope: full_text
---

# Claude Opus 4.5 降低浏览器使用中提示注入风险的进展

博客介绍提示注入如何威胁浏览器代理：网页、广告、脚本等不可信内容可能嵌入恶意指令，劫持代理执行外泄邮件等操作。Anthropic 通过强化学习训练模型拒绝恶意指令、部署分类器扫描不可信内容、并由人工红队持续测试。内部自适应 Best-of-N 攻击者评测显示，改进防护后 Sonnet 4、Sonnet 4.5、Haiku 4.5、Opus 4.5 的攻击成功率降至 2.0%、1.9%、2.4%、1.4%，Opus 4.5 最低；官方据此将 Claude for Chrome 从研究预览扩展至 Max 计划用户可用的 beta。

**阅读价值：**可用于了解浏览器代理面临的提示注入攻击面、三层防御思路（训练、分类器、红队），以及模型与防护改进的量化对比数据，便于评估部署浏览器代理时的安全风险。

**证据与限制：**数据来自 Anthropic 自建的内部自适应攻击者评测，每栏约 2200 至 3200 次尝试，非公开第三方基准；官方明确指出约 1% 的攻击成功率仍代表实质风险，提示注入问题未解决。

[原文](https://www.anthropic.com/research/prompt-injection-defenses)
