---
article_id: 483ab5238e88e5787fa2
source_content_hash: 8d0e84451e064466b3b9e67ab5421852a2e9379d5a56bb4c8de08993cd5db24b
generated_at: '2026-12-13T12:33:21+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8d0e84451e064466b3b9
source_anchor: we ran Claude over 25 projects (in a variety of languages), and it
  discovered 493 issues
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:21+00:00'
  source_content_hash: 8d0e84451e064466b3b9e67ab5421852a2e9379d5a56bb4c8de08993cd5db24b
  reading_scope: full_text
---

# 用 Claude 自动化缩减代码攻击面

Anthropic 报告了用 Claude 对 25 个开源项目（超过五百万行 C、C++、Java、PHP、Python 代码）做攻击面分析的结果：通过默认配置、配置组合冲突和早期可达性三种方法，共发现 493 个问题，包括 94 个会静默关闭安全控制的配置组合。案例研究中，Claude 发现 OpenSSH 10.4 默认配置下未认证客户端可达约 4500 行 ML-DSA-44 后量子签名解析代码，约占 sshd 预认证代码的 16%；相关修复已进入 10.5/10.6 版本。官方还将三种方法整合为一个可复用的 Claude skill，计划集成进 OSS-Scanner。

**阅读价值：**介绍了一条不依赖逐个找漏洞的软件安全思路：先绘制代码可达性，再把不必要暴露的功能移到认证之后或显式开启。开发者可参考文中三步式 skill 流程（默认配置、硬门控前代码、配置组合）用于自己的代码库，并了解 OpenSSH 案例中可借鉴的修复模式。

**证据与限制：**结果基于 Anthropic 自选的 25 个开源项目和其自报的发现数量，文中未说明独立复核比例；发现本身多为“扩大暴露面”类问题，官方说明其单独不构成可直接利用的漏洞。OpenSSH 修复由维护者合入，但整体方法的有效性评价仍属厂商自报，读者应以参考价值看待。

[原文](https://www.anthropic.com/research/attack-surface-reduction)
