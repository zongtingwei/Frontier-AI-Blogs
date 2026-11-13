---
article_id: 45f5df091824b27c1869
source_content_hash: 78d4dd40fac97f901932b68a8f8e1285afa5a267d4cb804f80987877c19463b5
generated_at: '2026-11-13T14:57:21+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 78d4dd40fac97f901932
source_anchor: a living document describing OpenAI’s processes to track, evaluate,
  forecast, and protect against catastrophic risks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:57:21+00:00'
  source_content_hash: 78d4dd40fac97f901932b68a8f8e1285afa5a267d4cb804f80987877c19463b5
---

# OpenAI Preparedness Framework（Beta版）：前沿模型灾难性风险追踪与治理框架技术报告

报告介绍OpenAI于2023年12月发布的Preparedness Framework（Beta版），用于追踪、评估、预测和防护强大模型带来的灾难性风险，定义为可造成数千亿美元经济损失或导致大量人员严重伤害或死亡的风险。框架包含五大要素：通过评测追踪风险水平、识别未知风险、建立安全基线、Preparedness团队执行落地工作、设立跨职能Safety Advisory Group（SAG）。报告将风险分为四类追踪类别——网络安全、CBRN（化学、生物、放射、核）、说服（Persuasion）和模型自主性，每类按低、中、高、危四级划分并给出具体阈值定义（如网络安全高危指工具增强模型可自主对加固目标开发高价值漏洞利用，模型自主性危级指模型可在野外自我复制生存或完全自主进行AI研究）。报告还给出Scorecard（记分卡）模板，区分缓解前与缓解后风险，规定只有缓解后风险不超过“中”级的模型可部署、不超过“高级”的模型可继续开发，并描述了由Preparedness团队、SAG、OpenAI领导层和董事会构成的治理与决策流程，以及第三方审计、安全演练、快速通道处理等问责机制。报告强调该框架是活文档，各级阈值设定属于推测性判断，将随研究进展持续更新。

**阅读价值：**了解前沿AI模型灾难性风险评估方法的参考：报告给出四类风险在每个等级下的具体定义、阈值理由及示例评测方案（如网络攻防评测、GPT与搜索引擎对比评测、钓鱼邮件评测等），以及缓解前/缓解后风险的双轨评测思路和内部治理决策流程设计，可用于设计模型安全评测体系或撰写类似的风险管理框架。

**证据与限制：**这是2023年12月的Beta版活文档，为OpenAI当时自我设定的流程承诺而非已验证成果；报告中各级阈值由OpenAI自行制定且承认属于推测性估计，Scorecard仅为示例模板，所有评测数值（X%、Y%）均为占位符，不代表真实评测结果；SAG成员由领导层任命、领导层可不经SAG决策，问责有效性取决于内部执行而非外部强制。

[原文](https://cdn.openai.com/openai-preparedness-framework-beta.pdf)
