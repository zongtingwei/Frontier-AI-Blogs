---
article_id: 4c7117fdbe92a84a8f00
source_content_hash: 6c9198b4d3dd6c365f3d9a3d77c41cbfa945fe84744856a845cc4a8c74829176
generated_at: '2026-11-13T15:10:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6c9198b4d3dd6c365f3d
source_anchor: HealthBench consists of 5,000 multi-turn conversations between a model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:10:38+00:00'
  source_content_hash: 6c9198b4d3dd6c365f3d9a3d77c41cbfa945fe84744856a845cc4a8c74829176
  editorial_correction:
    checked_at: '2026-11-13T15:42:04+00:00'
    reviewer: Codex exact source check
    note: Source describes model-generated realistic conversations, not 5,000 observed
      clinical chats.
---

# HealthBench 技术报告：面向医疗健康的大语言模型开放式评测基准

报告介绍 HealthBench，一个由 OpenAI 与 262 名医生（覆盖 60 个国家、26 个专科）共同构建的开源基准，用于衡量大语言模型在医疗健康场景下的表现与安全性。基准包含 5,000 段模拟真实场景的多轮健康对话（用户为普通个人或医疗专业人员），每段对话配有医生撰写的针对性评分细则，共 48,562 条独立评分标准，按紧急转诊、寻求背景信息、全球健康、健康数据任务、按专业水平定制沟通、不确定性应对、回复深度七个主题及准确性、完整性等五个行为轴分类。评分由经过医生判断验证的模型评分器（GPT-4.1）完成，元评估显示其与医生评分的一致性接近医生之间的一致性。结果显示模型进步迅速：GPT-3.5 Turbo 得分 16%，GPT-4o 为 32%，o3 达 60%；GPT-4.1 nano 以低 25 倍的成本超过 GPT-4o。报告还发布两个子集：仅含 34 条医生共识标准的 HealthBench Consensus，以及当前最高分仅 32% 的 HealthBench Hard。医生无辅助撰写的回复得分低于最新模型，医生也未能改进 2025 年 4 月模型的回复。最差情形可靠性（worst-at-16）和主动询问缺失背景信息的行为仍有较大改进空间。

**阅读价值：**研究者可用其开源代码与数据（simple-evals 仓库）对医疗场景下的模型进行可复现评测，并按主题和轴定位模型在完整性、上下文感知等维度的弱点；开发者可参照其元评估方法验证模型评分器可信度；报告的按标准细分结果可指导针对性改进。

**证据与限制：**评测针对单轮回复质量，不覆盖特定医疗机构工作流，也不测量真实健康结局、时间或成本节约等结果；除共识标准外，大部分评分细则由单名医生撰写，未经多医生验证；医生-医生及模型-医生一致性约在 55%-75% 之间，评分存在主观分歧；医生基线结果受任务设定影响，医生写回复并非其日常工作，需谨慎解读；模型-医生一致性元评估仅在共识标准上进行。

[原文](https://cdn.openai.com/pdf/bd7a39d5-9e9f-47b3-903c-8b847ca650c7/healthbench_paper.pdf)
