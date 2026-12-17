---
article_id: e86aae62215a24bc76a7
source_content_hash: ef3bbfa2a9d0a5326858f4f18e2f08bedc7c47c5bc623e635a97db3b4f7a6ce4
generated_at: '2026-12-17T05:38:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ef3bbfa2a9d0a5326858
source_anchor: GPT‑6 Cyber achieved code execution in every trial under conditions
  where a conventional exploit consistently failed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:38:41+00:00'
  source_content_hash: ef3bbfa2a9d0a5326858f4f18e2f08bedc7c47c5bc623e635a97db3b4f7a6ce4
  reading_scope: full_text
---

# 动态怪机编程：AI 模型在漏洞利用运行时自适应定制载荷

博客介绍 OpenAI 提出的“动态怪机编程”利用技术：模型在漏洞利用运行时读取目标实时状态（如堆内存内容）并动态选择下一步动作，而不是依赖预设脚本。在对 Ikotas Labs 发现的 NGINX HTTP/2 堆溢出漏洞（CVE-2026-123007）的测试中，硬编码利用在高负载 Rocky Linux 测试服务器上每次都中止，而由 GPT-6 Cyber 驱动的代理式利用在同样条件下每次均实现代码执行，且无需预先知道操作系统，还能在运行时判断 AVX-512 支持并验证信息泄露与远程代码执行两种影响。博客建议防御者将 AI 辅助测试纳入漏洞分级，并在证据支持时上调 CVSS 优先级。

**阅读价值：**帮助安全团队理解模型在运行时参与利用会改变漏洞可利用性评估：可用“影响≈利用可靠性×暴露系统数量×重要性”的框架，在真实测试环境中用模型实测漏洞可靠性、副作用、开发成本和适用目标，据此优先安排修复；对运维者的直接行动是升级到 F5 已发布的 NGINX Open Source 1.31.9 或 1.30.7 修复版本。

**证据与限制：**结果基于 OpenAI 在 Rocky Linux 测试服务器上对单一 NGINX HTTP/2 漏洞的自报测试，未涵盖其他漏洞、软件或真实生产环境；成功率数字来自其自身实验条件，不代表对所有目标的通用表现；官方称相关防御指引、开源技能或测试工具仍在评估与规划中，尚未发布。

[原文](https://openai.com/index/dynamic-weird-machine-programming)
