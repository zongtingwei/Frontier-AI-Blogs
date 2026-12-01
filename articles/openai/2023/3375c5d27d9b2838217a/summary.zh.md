---
article_id: 3375c5d27d9b2838217a
source_content_hash: 6552aa066373124c6936e86bc636c6c2341790200ee35647888fc98b1f7aa276
generated_at: '2026-12-01T04:38:19+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6552aa066373124c6936
source_anchor: passes a simulated bar exam with a score around the top 10% of test
  takers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-01T04:38:19+00:00'
  source_content_hash: 6552aa066373124c6936e86bc636c6c2341790200ee35647888fc98b1f7aa276
  reading_scope: full_text
---

# GPT-4 发布：多模态大模型与评测结果介绍

博客介绍 OpenAI 发布 GPT-4，一个接受图像和文本输入、输出文本的多模态大模型。官方报告称其在多项专业与学术考试基准上达到人类水平，例如模拟律师资格考试成绩位于前10%左右，而 GPT-3.5 约为后10%；在26种语言中的24种上，GPT-4 的 MMLU 翻译版成绩超过 GPT-3.5 的英文成绩。经过6个月基于对抗测试的对齐迭代，模型在事实性评测上比 GPT-3.5 高40%，对违禁内容的响应倾向降低82%；当时文本输入已通过 ChatGPT Plus 和 API 提供，图像输入仍是研究预览，并开源了 OpenAI Evals 评测框架。

**阅读价值：**了解 GPT-4 发布时官方报告的能力基准、多语言表现、安全缓解措施与 API 定价（8K 上下文每千提示 token 0.03 美元）；OpenAI Evals 可用于搭建自定义模型评测基准并跟踪版本性能变化。

**证据与限制：**考试基准中少数题目在训练中被模型见过，官方称结果仍具代表性但非完全干净；事实性和安全改进数据来自 OpenAI 内部评测；模型仍会产生幻觉、推理错误且校准经后训练后下降；训练性能可预测性基于从1万倍小计算量模型外推，属 OpenAI 自报方法。

[原文](https://openai.com/index/gpt-4-research)
