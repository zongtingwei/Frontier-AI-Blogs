---
article_id: d78a27ea5811605b88b5
source_content_hash: d03b87e56afc01ce9772d745e38b3ed5d7b0d2ff5d6e08d371a9442dee59a990
generated_at: '2026-12-16T03:46:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d03b87e56afc01ce9772
source_anchor: downloaded and executed a malicious version of Axios (version 1.14.1)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:46:14+00:00'
  source_content_hash: d03b87e56afc01ce9772d745e38b3ed5d7b0d2ff5d6e08d371a9442dee59a990
  reading_scope: full_text
---

# OpenAI 对 Axios 开发者工具供应链攻击事件的回应

2026年3月31日，第三方开发者库 Axios 在一次软件供应链攻击中被污染，OpenAI 用于 macOS 应用签名的 GitHub Actions 工作流下载并执行了恶意版本（1.14.1）。分析认为签名证书很可能未被窃取，但官方仍视为已泄露并轮换证书，且已确认相关签名材料未被滥用、产品与用户数据未见受影响的证据。官方要求 macOS 用户在 2026年5月8日前更新 ChatGPT Desktop、Codex App、Codex CLI 和 Atlas 到新证书签名的版本。

**阅读价值：**帮助 macOS 用户判断是否需要更新 OpenAI 桌面应用，了解受影响的版本号、更新截止日期、密码与 API 密钥不受影响的结论，以及如何避免从邮件或第三方站点下载假冒安装包。对开发者也有参考价值：事故根因是工作流配置问题（使用浮动标签而非固定 commit hash、未设置 minimumReleaseAge），可作为 CI/CD 安全配置的教训。

**证据与限制：**内容为 OpenAI 官方对当时事件的说明与自查结论，时间、版本号和后续处置以官方页面为准；事件为第三方报告的供应链攻击，实际影响范围依赖官方取证分析；“无证据表明受影响”不等于完全排除风险。

[原文](https://openai.com/index/axios-developer-tool-compromise)
