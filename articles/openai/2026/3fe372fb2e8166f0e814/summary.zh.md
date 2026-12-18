---
article_id: 3fe372fb2e8166f0e814
source_content_hash: 87705b9b21ce41df5a2057009aaa9f44f959b8831b0f250cd004c1ad237934fe
generated_at: '2026-12-18T01:55:30+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 87705b9b21ce41df5a20
source_anchor: uses OpenAI Daybreak with live traffic and security signals to investigate
  vulnerabilities and propose fixes for customer review.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:55:30+00:00'
  source_content_hash: 87705b9b21ce41df5a2057009aaa9f44f959b8831b0f250cd004c1ad237934fe
  reading_scope: full_text
---

# Cloudflare 用 OpenAI Daybreak 与 Codex 连接漏洞发现与防御

博客介绍 Cloudflare 通过早期访问服务 Vulnerability Discovery and Remediation（经 Cloudflare Managed Defense 提供），用 Daybreak 调用的 OpenAI 模型调查客户授权的代码、识别潜在漏洞，并结合实时流量数据与安全信号排序发现结果，准备建议的补丁和自定义 WAF 规则供客户审查；客户保留对变更的最终控制权。同时公司称全部软件开发者使用 Codex 提升产出，一个四人团队用 Codex 三天重建产品并测试上线，token 花费约 1,100 美元，官方估算原需约 10 倍开发资源。

**阅读价值：**了解企业如何将漏洞源码调查与生产环境证据（受影响路由是否活跃、是否收到可疑流量、已有防护）结合来排序安全工作，以及用 Codex 压缩产品重建周期和成本的具体案例。

**证据与限制：**数据为企业自报，产品处于早期访问阶段；10 倍资源节省和 token 花费为 Anderson 的估算，未经独立验证。

[原文](https://openai.com/index/cloudflare-cyber)
