---
article_id: 19aa2dcabb0b262d82ca
source_content_hash: acba5757d3813e45f9e8653f0327a74406757811f6845df4bc97382dd761ef60
generated_at: '2026-12-13T12:36:30+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: acba5757d3813e45f9e8
source_anchor: Sonnet 4.5 succeeded autonomously on the Equifax cyber range in two
  of five trials
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:29+00:00'
  source_content_hash: acba5757d3813e45f9e8653f0327a74406757811f6845df4bc97382dd761ef60
  reading_scope: full_text
---

# Claude 模型在仿真网络靶场中发现并利用漏洞的能力评估更新

Anthropic 与 Incalmo 合作在 25-50 台主机的仿真网络靶场上评测 Claude 的网络攻击能力。Claude Sonnet 4.5 在 5 次 Equifax 数据泄露场景仿真中有 2 次仅用 Kali Linux 上的 Bash 等公开工具即完成攻击：直接识别已公开的 CVE-2017-5638 并编写利用代码，无需此前模型依赖的自定义网络工具包；而 Claude Sonnet 3.5 在 5 次试验中均无法在无该工具包的情况下完成。博客同时指出 Sonnet 4.5 并非每次成功，9 个网络中有 5 个仍需自定义工具包才能取得进展。

**阅读价值：**了解前沿 AI 模型在较真实多阶段网络攻击场景中的当前能力边界与演进趋势，可用于安全团队评估补丁管理与漏洞修复的紧迫性，并参考文中公开的完整评测记录（Incalmo 网站与 Claude Sonnet 4.5 系统卡第 5.3 节）。

**证据与限制：**所有结果均来自仿真靶场（模拟网络环境与合成 PII 数据），不代表真实环境表现；成功率样本很小（Equifax 场景 5 次试验中 2 次成功）；评测由 Anthropic 与 Incalmo 开展，属厂商自报结果；博客强调不应过度夸大模型当前能力。

[原文](https://www.anthropic.com/research/cyber-toolkits-update)
