---
article_id: 0c723efc21d3921d5de1
source_content_hash: ad591b3beca7b545f2513d96ac559769b4b0254a9c38c6d1431bfccd98a82fbf
generated_at: '2026-11-19T05:31:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ad591b3beca7b545f251
source_anchor: we introduce CL-bench Life, a fully human-curated benchmark comprising
  405 context-task pairs and 5,348
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:31:39+00:00'
  source_content_hash: ad591b3beca7b545f2513d96ac559769b4b0254a9c38c6d1431bfccd98a82fbf
  reading_scope: full_text
---

# CL-bench Life：评测语言模型从真实生活情境中学习能力的基准报告

报告介绍CL-bench Life，一个由腾讯混元团队与复旦大学合作的、完全人工标注的真实生活情境学习基准，包含405个情境-任务对和5,348条验证rubric，覆盖三类情境：沟通与社交互动（聊天、会议、社区讨论）、碎片化信息与修订（笔记、公开信息、创作修订史）、行为记录与活动轨迹（游戏日志、数字足迹、自我追踪数据）。情境自包含，模型无需外部检索即可解题，用GPT-5.1（高推理档）作为裁判，按二元rubric判定，任务需通过全部rubric才算解决；人工抽检显示评测准确率超过90%。报告评测十个前沿语言模型（推理模式、三次运行取均值），最高分GPT-5.4仅19.3%任务解决率，平均13.8%；碎片化信息与修订类最难，自我追踪轨迹是最难的子类（最好仅10.4%）。开启推理普遍提升成绩但增益随推理token递减；成绩与上下文长度弱相关，说明问题不只是长上下文能力。错误分析显示“误用上下文”是主要失败模式（多模型超76%），群聊场景中角色混淆突出；去掉上下文后GPT-5.4降至1.7%，证明任务无法靠参数知识解决；Pass@k在k=8后快速饱和、Pass^k随k骤降，表明瓶颈在情境学习本身。

**阅读价值：**可用于了解当前前沿模型在真实生活情境（群聊、个人档案、行为日志）上推理能力的实际水平与失败模式；研究者可参考其三分类情境体系、rubric设计（与情境解耦）、裁判一致性（Cohen's κ 0.710–0.773）和阈值、Pass@k/Pass^k等评测方法，用于设计或选择情境学习评测。

**证据与限制：**评测依赖GPT-5.1作为裁判，成本高，较小或开源裁判模型存在偏差；基准仅覆盖纯文本情境，不含多模态；各模型成绩基于官方API的三次运行，结果受API版本与推理档位影响；情境构造细节因政策限制未完整披露；结论反映报告评测时点的模型表现，不构成对产品当前能力的判断。

[原文](https://raw.githubusercontent.com/Tencent-Hunyuan/CL-bench/main/clbench-life-paper.pdf)
