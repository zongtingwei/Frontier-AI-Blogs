---
article_id: d63866e4506b41f8fd70
source_content_hash: 1c9dbcfc68a8270e327d021767f90644a6b738f8bb0136aefeb185235d364b94
generated_at: '2026-11-13T08:25:46+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d228aa738f1a1c
source_anchor: even the most advanced systems will sometimes struggle to predict age
validation: schema, Chinese text, exact source anchor, source version
---

# 逐步构建年龄预测机制

文章介绍 OpenAI 当时正在构建的年龄预测系统，目标是识别用户是否未满18岁，并自动应用相应内容政策。年龄信息不足时拟默认采用青少年体验，同时让成年人通过证明年龄解锁成人功能。作为过渡，官方预告月底推出账户关联、功能限制、禁用时段和急性危机通知等家长控制，并说明极少数紧急情况下可能联系执法部门。

**阅读价值：**为理解年龄不确定时的默认策略，以及年龄预测与家长控制之间的衔接提供参考。

**证据与限制：**这是开发方向和功能预告，未给出年龄预测准确率或完整验证流程；文章承认先进系统也可能判断困难，不能视为已可靠识别所有未成年人。

[原文](https://openai.com/index/building-towards-age-prediction)
