---
article_id: 3f74f0c4d15c0fd10bed
source_content_hash: 3a1bc95aff97a3c9709d4c6497447e4436a10ca5215229a524022b1517b9ec67
generated_at: '2026-11-13T08:11:50+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 0b0b4aab20c66b
source_anchor: We send the message text to the LLM Judge via the API.
validation: schema, Chinese text, exact source anchor, source version
---

# MagicSchool 谈如何为数百万次学生对话构建安全审核层

访谈介绍 MagicSchool 使用 Haiku 4.5 作为审核裁判，通过定制提示识别学生消息中的自伤或心理困扰信号，每月实时审核八百万至一千万条消息。公司报告相关误报率降至此前约三分之一，并强调减少误报有助于维持教师对警报的信任。消息触发标记后，教师收到应用内提醒，独立的学生端工具提供回应；后续处置依学区政策而定，平台另设红队测试和持续自动评估。

**阅读价值：**为教育平台设计风险审核提供参考：明确审核目标、用真实及边界案例迭代提示，并将告警、学生端回应和学校人工处置流程分别设计。

**证据与限制：**误报改善为企业自报，未披露基线误报率、召回率或详细评测样本，不能据此确认漏报风险降低。该系统识别风险信号，不构成临床诊断或干预疗效证据；课后人工审核安排因学校而异。

[原文](https://claude.com/customers/magicschool-qa)
