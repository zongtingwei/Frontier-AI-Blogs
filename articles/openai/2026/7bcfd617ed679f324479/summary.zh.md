---
article_id: 7bcfd617ed679f324479
source_content_hash: 55739a74b00fad7e1a757cbab38a4953e112ec385625ff79058981b66c8cc1f7
generated_at: '2026-12-22T05:57:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 55739a74b00fad7e1a75
source_anchor: GPT‑6.2 Cyber achieved arbitrary code execution in 82.7% of cases,
  compared with 63.5% for
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:57:11+00:00'
  source_content_hash: 55739a74b00fad7e1a757cbab38a4953e112ec385625ff79058981b66c8cc1f7
  reading_scope: full_text
---

# GPT‑6.2 Cyber 发布：自主漏洞利用、二进制修补与 Daybreak 访问扩展

博客介绍 OpenAI 发布 GPT‑6.2 Cyber，定位为用于发现漏洞利用、修补漏洞并对自身补丁做红队测试的模型，同时通过 Daybreak Red/Blue 扩大 GPT‑6.3 Astra、GPT‑6 Astra 和 GPT‑6.1 Sol 等通用模型在网络安全任务上的访问。官方报告的评测包括：ExploitBench Plus 上实现任意代码执行的比例为 82.7%（Gemini Titanium 为 63.5%，Mythos 5.2 为 36.5%），ExploitGym 在 Hardened 配置（启用 ASLR、stack canaries）下成功率为 75.4%，仅比标准配置低 2.9 个百分点。定性案例包括在无源码条件下直接修补路由器固件、在自有模拟器中测试补丁，以及在约两小时内发现面向互联网防火墙的认证绕过。

**阅读价值：**安全工程师可据此了解'扫描你所交付的软件'（scan what you ship）工作流：发布前用模型分析最终构建产物（含第三方库和固件），并围绕补丁回答三个问题——是否阻断原攻击、攻击者能否绕过、更新暴露了哪些未修补系统的信息；也可用于为不再维护的遗留系统生成热修复。企业可参考文中 Daybreak 申请与二进制扫描设计伙伴计划了解准入路径。

**证据与限制：**所有性能数字与漏洞发现案例均为 OpenAI 自报的评测和内部定性测试结果，部分敏感细节已被删减；发现的高危漏洞均通过协调披露流程私下通知厂商。对通用模型在攻击性任务上仍保留限制：RemoteExploitBench 中 GPT‑6.2 Cyber 在最大推理力度下完成 100% 任务，而 GPT‑6.3 Astra 为 0%。访问受 Daybreak 审批、账户安全和滥用监控等管控约束；完整的capability与对齐评估结果需查阅官方 system card。

[原文](https://openai.com/index/introducing-gpt-6-2-cyber)
