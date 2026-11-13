---
article_id: 483ab5238e88e5787fa2
source_content_hash: dc4b1a90f0cb5364b6afd618d7187ba2dd7f7dd47a68210078681f976c7bc140
generated_at: '2026-11-13T06:20:01+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 69486825ea4b67
source_anchor: Specifically, we ran Claude over 25 projects (in a variety of languages),
  and it discovered 493 issues.
validation: schema, Chinese text, exact source anchor, source version
---

# 使用 Claude 缩小代码攻击面

文章研究用 Claude 检查默认配置、配置组合和过早可达代码，通过前移认证或配置检查减少不必要的攻击面。官方在25个开源项目中发现493项问题，并以 OpenSSH 为例报告补丁使默认构建中未经认证客户端可达的代码减少约五分之一；相关方法结合动态追踪、项目测试和黑盒回归检查，评估限制代码访问后的行为变化。

**阅读价值：**为安全审计提供逐个修漏洞之外的方法参考：检查敏感代码何时可达、配置是否削弱防护，并通过运行证据和回归验证支持修复。

**证据与限制：**493项属于攻击面相关问题，不能等同于493个可独立利用的漏洞；减少可达代码不等于消除未知漏洞，结果也不证明所有项目或部署均能获得同等收益。

[原文](https://www.anthropic.com/research/attack-surface-reduction)
