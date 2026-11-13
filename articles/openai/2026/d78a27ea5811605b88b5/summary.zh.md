---
article_id: d78a27ea5811605b88b5
source_content_hash: 8d20de740442203fd35b0ac1090576cd3378c1ba703bfbc7bb590380366d74b1
generated_at: '2026-11-13T06:26:58+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: e03f6cbadfb298
source_anchor: We have found no evidence that OpenAI products or user data were compromised
  or exposed.
validation: schema, Chinese text, exact source anchor, source version
---

# OpenAI 对 Axios 开发工具被入侵事件的响应

文章披露，2026年3月31日，OpenAI 的 macOS 签名工作流下载并执行了恶意 Axios 1.14.1，该流程可访问代码签名证书及公证材料。官方判断证书很可能未被成功窃取，但仍按泄露处理并轮换，要求用户在5月8日前更新相关应用。调查未发现用户数据、产品或已发布软件被入侵的证据，并将根因归于工作流使用浮动标签且未配置新包最低发布时长。

**阅读价值：**提供软件供应链事件中签名凭据风险评估、证书轮换、公证核验和客户端更新安排的具体案例，可用于审查构建发布流程。

**证据与限制：**“未发现证据”和“很可能未被窃取”不构成绝对排除；结论基于当时调查，影响范围为相关 macOS 应用，文中的更新期限和版本属于历史处置要求。

[原文](https://openai.com/index/axios-developer-tool-compromise)
