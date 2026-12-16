---
article_id: 320e2d020fad198dfb97
source_content_hash: 255c89ac3b059954e4e5bedadd6fac87765d272f54b9a7591987978cce395125
generated_at: '2026-12-16T04:24:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 255c89ac3b059954e4e5
source_anchor: a comprehensive benchmark that evaluates graduate-level knowledge and
  reasoning capabilities across 285 disciplines
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:24:22+00:00'
  source_content_hash: 255c89ac3b059954e4e5bedadd6fac87765d272f54b9a7591987978cce395125
  reading_scope: full_text
---

# SuperGPQA 技术报告：覆盖285个研究生学科的大语言模型评测基准

该报告介绍SuperGPQA，一个覆盖13个学科门类、72个领域、285个研究生级学科、共26,529道多选题的LLM评测基准，平均每题9.67个选项，每学科至少50题，并强调覆盖轻工业、农业、服务等长尾领域。数据构建分为来源筛选、转录和质量检验三大阶段，采用超过80名专家标注者与SOTA LLM协作的人机协同过滤机制，经过规则、模型、人工三阶段质检去除简单或含混问题。评测涵盖6个推理模型、28个对话模型和17个基座模型，采用零样本（对话/推理模型）与五样本（基座模型）设置，温度为0。结果显示当前最强模型仍有较大提升空间：推理模型DeepSeek-R1取得最高总体准确率61.82%，o1-2024-12-17和DeepSeek-R1-Zero为60.24%。报告发现指令微调显著提升成绩（DeepSeek-V3为47.40 vs 基座32.14）、更强模型在不同难度划分上表现更均衡，且专有模型新版本成绩随时间递增（GPT-4o系列39.76→41.64→44.40），报告推测这反映开发者对长尾知识的重视。学科区分度分析显示历史（CV=0.175）和法律（CV=0.126）区分度最高，军事科学、工程和管理区分度最低。鲁棒性测试用24种语义等价提示词验证，最大标准差为1.37%。

**阅读价值：**可用于了解一个覆盖长尾学科的LLM评测基准的设计方法（人机协同出题与三阶段质检流程）、50余个模型的分数明细，以及推理模型、指令微调、模型版本迭代等因素对研究生级知识推理能力的影响；其标注流程经验对构建类似规模基准有方法论参考价值。

**证据与限制：**评测结果为模型在给定多选题上的自动化准确率，受题目难度分布与命题质量影响；学科分布明显偏向STEM（科学、工程、医学合计占77.2%），非STEM学科样本量较小；报告自述部分模型成绩差异可能提示数据泄露，且中国厂商模型的优势可能部分来自题目来源与中文教材的关联。所有结论基于报告发布时的模型版本，不能直接外推到后续模型。

[原文](https://arxiv.org/pdf/2502.14739)
