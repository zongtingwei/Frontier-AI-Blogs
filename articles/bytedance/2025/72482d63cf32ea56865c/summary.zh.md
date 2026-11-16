---
article_id: 72482d63cf32ea56865c
source_content_hash: 81eae3b0bc27746e56b03b9c7defae23811d603d13e271afeaa5d9d924105c7b
generated_at: '2026-11-16T08:44:24+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 81eae3b0bc27746e56b0
source_anchor: the current most advanced model DeepSeek-R1 is only 61.82% accurate
  on SuperGPQA
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:44:24+00:00'
  source_content_hash: 81eae3b0bc27746e56b03b9c7defae23811d603d13e271afeaa5d9d924105c7b
  reading_scope: full_text
---

# 字节跳动豆包（Seed）团队发布覆盖285个学科的开源基准 SuperGPQA

豆包（Seed）团队联合 M-A-P 开源社区发布开源基准 SuperGPQA，覆盖13个学科大类、72个领域、285个研究生级学科，共26,529道选择题，平均9.67个选项，42.33%的题目需要数学计算或严格推理。数据集由80余名专家标注者通过来源筛选、转录和质量检查三阶段专家-LLM协作流程构建。评测显示最强推理模型 DeepSeek-R1 准确率仅61.82%，Doubao-1.5-pro 在聊天模型中以55.09%排名第一。

**阅读价值：**可用于评估 LLM 在长尾学科（轻工业、农业、服务业等）的专业知识与推理上限；数据、代码和论文均已开源，可复现评测或构建类似基准；文章披露的各模型分学科成绩可作为模型选型参考。

**证据与限制：**结果为博客介绍时的模型评测数据，模型表现会随版本更新变化；评测采用选择题形式，温度设为0，推理模型 token 上限32K，与其他基准的可比性受设置影响；评测结果反映基准上的表现，不直接等同于真实专业场景能力。

[原文](https://seed.bytedance.com/en/blog/doubao-seed-team-launched-supergpqa-an-open-source-benchmark-test-set-covering-285-disciplines)
