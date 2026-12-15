---
article_id: 929b9ea6b3b22b1ed9ec
source_content_hash: e81c03ba67ba5f73fc1ff45db50024534a84e6da945cdd81aa1cfc4e78c1b325
generated_at: '2026-12-15T03:53:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e81c03ba67ba5f73fc1f
source_anchor: Raised accuracy on its sealed holdout set from about 90% to 97%, as
  of December 2026
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:53:42+00:00'
  source_content_hash: e81c03ba67ba5f73fc1ff45db50024534a84e6da945cdd81aa1cfc4e78c1b325
  reading_scope: full_text
---

# Doppel 官方案例：用 Claude 构建可自修复的钓鱼防御系统

博客介绍 Doppel 如何用 Claude 构建自愈式检测系统：当出现漏报或误报时，Claude 负责诊断检测失败原因并提出修复建议，再由独立验证器和封存测试集筛选，最后由人工审核部署。官方数据显示，检测修复时间从数天或数周缩短到数小时，封存测试集准确率从约90%升至97%（截至2026年12月），合法邮件误报率下降约68%，且恶意邮件召回率未下降。调查代理在深挖测试中还从单个未被标记的 URL 溯源出十余个针对性钓鱼诱饵。

**阅读价值：**展示在企业安全场景落地自修复检测循环的具体架构：模型选择靠金标数据集与封存测试集评估、提出修复的模型与批准环节分离、评估只针对检测逻辑不可改动。对设计具备人类审核闭环的安全自动化系统有直接参考价值；按'每完成任务成本'而非'每 token 成本'选择模型的思路也可借鉴。

**证据与限制：**数据来自 Doppel 自报的官方案例，为特定企业环境下的结果，未经独立评测；深挖测试数据对应2026年10月的单次对照，准确率提升为官方报告口径；目前每项修复仍需人工审核部署，且博客未给出误报下降指标的完整统计方法。

[原文](https://claude.com/customers/doppel)
