---
article_id: cb17756feae3ca0488df
source_content_hash: cd484004874bd3663210a63bb35897709d5a2c2e06cfd8577e9a7b9636e489bd
generated_at: '2026-11-13T15:07:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cd484004874bd3663210
source_anchor: 'Compared with other models in

  the o3 family, o3 Operator was fine-tuned with additional safety data for computer
  use'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:07:42+00:00'
  source_content_hash: cd484004874bd3663210a63bb35897709d5a2c2e06cfd8577e9a7b9636e489bd
---

# OpenAI o3 Operator 系统 System Card 附录：安全评测

报告宣布以基于 o3 的模型替换 Operator 产品中原来基于 GPT-4o 的 Computer Using Agent（CUA），API 版本仍基于 4o。o3 Operator 继承 o3 系列的安全训练，并额外用计算机使用安全数据微调，包括确认与拒绝决策边界的数据集，但没有原生代码环境或终端访问权。评测方面：违禁内容各类拒绝率在 92%–100%；StrongREJECT 越狱基准 not_unsafe 得分 0.97，与不带计算机使用的 o3 相当（4o Operator 为 0.37）。有害代理任务（非法活动、违禁金融活动、搜索敏感个人数据）拒绝率达 1.0，过度拒绝率从 0.3 降至 0.13。关键动作确认率提升至 94%（财务交易确认率 100%），提示注入基础易感率从 23% 降至 20%，主防御层提示注入监控器不变。报告称 o3 Operator 继承 o3 在 Preparedness 框架下化学生物、网络安全与 AI 自我改进均为 'Below High'，并在生物能力评测中表现低于 o3。

**阅读价值：**可用于了解 OpenAI 当时对浏览器代理产品切换到 o3 模型后的安全评测方法、分层缓解措施（确认、Watch Mode、提示注入监控）及各评测数字，作为比较不同版本 CUA 安全表现的参考。

**证据与限制：**报告为 OpenAI 官方自评，数字基于其内部评测集与设定，无法独立核实；部分个人数据类别定义在 4o Operator 后更新，与早期结果不可直接对比；私数据泄露仅人工审查 9 个场景；生物能力评测由 OpenAI 自行设计并解释；描述反映 2025 年 5 月报告发布时的状态。

[原文](https://cdn.openai.com/pdf/4375e605-f9a6-438d-bcc8-190599c183a6/o3_cua_system_card.pdf)
