# OpenAI 对 Axios 开发者工具供应链攻击事件的回应

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-10

2026年3月31日，第三方开发者库 Axios 在一次软件供应链攻击中被污染，OpenAI 用于 macOS 应用签名的 GitHub Actions 工作流下载并执行了恶意版本（1.14.1）。分析认为签名证书很可能未被窃取，但官方仍视为已泄露并轮换证书，且已确认相关签名材料未被滥用、产品与用户数据未见受影响的证据。官方要求 macOS 用户在 2026年5月8日前更新 ChatGPT Desktop、Codex App、Codex CLI 和 Atlas 到新证书签名的版本。

### 用途

帮助 macOS 用户判断是否需要更新 OpenAI 桌面应用，了解受影响的版本号、更新截止日期、密码与 API 密钥不受影响的结论，以及如何避免从邮件或第三方站点下载假冒安装包。对开发者也有参考价值：事故根因是工作流配置问题（使用浮动标签而非固定 commit hash、未设置 minimumReleaseAge），可作为 CI/CD 安全配置的教训。

### 证据与限制

内容为 OpenAI 官方对当时事件的说明与自查结论，时间、版本号和后续处置以官方页面为准；事件为第三方报告的供应链攻击，实际影响范围依赖官方取证分析；“无证据表明受影响”不等于完全排除风险。

[原文](https://openai.com/index/axios-developer-tool-compromise)
