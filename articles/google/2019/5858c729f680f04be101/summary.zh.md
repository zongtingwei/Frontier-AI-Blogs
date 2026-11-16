---
article_id: 5858c729f680f04be101
source_content_hash: 88e7046f8fffd028d3ae01fcaf657158e7eaa8eed653549cdf7a69996844f406
generated_at: '2026-11-16T12:53:12+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 88e7046f8fffd028d3ae
source_anchor: a one-time use code, generated using a security key, that can be used
  to log in on legacy platforms
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:11+00:00'
  source_content_hash: 88e7046f8fffd028d3ae01fcaf657158e7eaa8eed653549cdf7a69996844f406
  reading_scope: full_text
---

# G Suite 新增安全码登录以支持安全密钥不可用的场景

博客介绍 G Suite 新增安全码登录选项：安全码是使用安全密钥生成的一次性代码，可在不支持安全密钥的旧平台（如 Internet Explorer、Safari、iOS 应用、远程桌面和不支持 FIDO 协议的应用）上登录。对执行 Any 或 Any except verification codes via text, phone call 两步验证政策的域默认开启；执行 only security key 政策的域默认关闭，管理员可在管理控制台按域、OU 或组开启。

**阅读价值：**帮助管理员评估是否在安全密钥无法直接使用的工作流中启用安全码，并为用户提供在旧浏览器中生成和输入安全码的流程（g.co/sc）。

**证据与限制：**博客提示仅使用安全密钥可提供对钓鱼的最大防护，启用安全码前需评估组织需求；内容为 2019 年 6 月公告，描述当时的政策与发布时间。

[原文](https://workspaceupdates.googleblog.com/2019/06/security-codes-and-security-keys.html)
