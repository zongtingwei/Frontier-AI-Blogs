---
article_id: 95b7e4c31688fac7ba9a
source_content_hash: 32b7950d9ad2bc93a61120681ca241711bcc30798c141ea1ab8bd1eff6e1ca1d
generated_at: '2026-11-13T07:01:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 8c69871e6dd9f0
source_anchor: We have seen Mythos Preview write exploits in hours that expert penetration
  testers said would have taken
validation: schema, Chinese text, exact source anchor, source version
---

# 评估 Claude Mythos Preview 的网络安全能力

Anthropic 报告了 Mythos Preview 在漏洞发现、利用开发和闭源软件逆向工程中的内部测试，结合基准与真实零日漏洞案例说明其能力变化。官方报告模型发现了长期存在的 OpenBSD、FFmpeg 漏洞，并在 FreeBSD 和 Linux 案例中生成可运行的漏洞利用，同时说明部分发现未能成功利用。文章介绍隔离测试、人工核验及协调披露流程，并建议防守方缩短补丁周期、扩展自动化分诊与响应。

**阅读价值：**为安全团队评估模型辅助漏洞研究提供方法参考，尤其有助于区分发现缺陷、验证严重性和完成实际利用这三个阶段。

**证据与限制：**主要证据来自官方测试，超过99%的发现当时尚未修补，多数细节无法公开核验；已知漏洞实验不能完全排除训练记忆影响，部分展示还依赖特定权限配置。

[原文](https://www.anthropic.com/research/mythos-preview)
