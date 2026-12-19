---
article_id: 14e90e72d3401ddf817f
source_content_hash: 228328b6c15171100cd54f800a6285a25cfb047ea20250608ffa18fa710a17fe
generated_at: '2026-12-19T06:30:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 228328b6c15171100cd5
source_anchor: a 51% relative improvement on ExploitGym and a step function improvement
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:30:57+00:00'
  source_content_hash: 228328b6c15171100cd54f800a6285a25cfb047ea20250608ffa18fa710a17fe
  reading_scope: full_text
---

# GPT‑6 Cyber 发布：面向对齐的网络攻防能力介绍

博客介绍 GPT‑6 Cyber，定位为在授权范围内发现并验证漏洞的安全研究模型。ExploitGym 得分 48.5%（GPT‑5.6 Cyber 为 32.1%，官方称相对提升 51%）；对齐评测中不越权攻击范围外服务的比例达 99.93%（无部署提示）和 100%（有部署提示）。实际应用包括开发 948 个 Linux 提权 exploit、在 Firefox 中发现 81 个此前未知的高危漏洞，Mozilla 已发布部分修复；博客还介绍 Daybreak Red/Blue 访问体系、滥用监控与关键基础设施防护措施，并按 Preparedness Framework 将该模型评级为 Critical。

**阅读价值：**了解该模型在漏洞利用、网页渗透测试（RemoteExploitBench、Web 评测 recall 40.3%）和对齐评测上的具体数据，以及安全团队应用案例与访问申请方式的参考。

**证据与限制：**各项成绩、漏洞发现数量与评级均为 OpenAI 自报，评测在受控环境进行；与 Dragos 的关键基础设施评估基于其报告，完整结果见系统卡。实际生产效果因环境而异。

[原文](https://openai.com/index/introducing-gpt-6-cyber)
