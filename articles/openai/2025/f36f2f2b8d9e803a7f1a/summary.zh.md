---
article_id: f36f2f2b8d9e803a7f1a
source_content_hash: 4c2bb5d7a1c4db5acbc92190c15e2363e5a47f255d156df0edd76b0458955b7b
generated_at: '2026-11-13T14:57:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4c2bb5d7a1c4db5acbc9
source_anchor: we have decided to treat this launch as High capability in the Biological
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:57:17+00:00'
  source_content_hash: 4c2bb5d7a1c4db5acbc92190c15e2363e5a47f255d156df0edd76b0458955b7b
---

# ChatGPT Agent 系统卡：智能体能力与安全评测报告

报告介绍 ChatGPT agent——与 OpenAI o3 同族的智能体模型，整合 deep research 的多步研究、Operator 的远程可视化浏览器、带网络限制的终端工具及 Connectors 数据连接。安全评测方面，标准违禁内容评测接近饱和（多数类别 not_unsafe 为 1.000），更具挑战性的 Production Benchmarks 上普遍优于 o3；幻觉评测中 SimpleQA 准确率 0.914（幻觉率 0.079）、PersonQA 准确率 0.943，均低于开启浏览的 o3。针对提示注入攻击，报告采用多层缓解：安全训练、自动监控过滤器、用户确认、敏感场景下的 watch mode、终端网络限制及禁用记忆功能，其中主动数据外泄视觉浏览器测试通过率 67%。关键能力评估上，OpenAI 按预防性原则将该模型在 Preparedness Framework 中定为生物化学领域 High 能力并激活相应保障，尽管无明确证据表明其能显著帮助新手造成严重生物危害。生物评测含长篇生物风险问题、ProtocolQA 开放式问答及 SecureBio 外部评估（World-Class Biology 子集上 agent 答对 4 题，o3 约 1.5 题）。网络安全 CTF 与 cyber range 结果与 o3、o4-mini 相当，低于 High 阈值；AI 自我改进评测（SWE-bench Verified、PaperBench 等）未见提升。保障体系包括模型安全训练、覆盖全部流量的两级系统监控（生物主题分类器召回率 0.960）、账号级执法、快速修复协议、漏洞赏金和可信访问计划。新手提升红队测试显示使用 agent 对 Abrin/Anthrax 测验得分无显著大效应。

**阅读价值：**了解 2025 年 7 月 OpenAI 对智能体产品的官方安全评测方法与数值基线：包括提示注入多层防御设计、生物风险 High 能力定级的依据与保障架构、以及 CTF、cyber range、SWE-bench 等评测设置，可用于对比其他智能体系统的风险缓解框架与评测设计。

**证据与限制：**数据为 OpenAI 自报的发布时评测结果，评测仅代表能力下限，额外提示或微调可能引出更高能力；生物化学 High 定级为预防性决策而非明确证据；browse 评测可能存在污染问题；新手提升测试为模拟实验条件，非真实威胁场景；缓解措施可能随部署迭代调整。

[原文](https://cdn.openai.com/pdf/839e66fc-602c-48bf-81d3-b21eacc3459d/chatgpt_agent_system_card.pdf)
