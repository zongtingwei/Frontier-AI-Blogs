---
article_id: 72482d63cf32ea56865c
source_content_hash: a348a6c5674017d5efa1a5cd624fc500f6fb6366c56446de67c998a08ede1ad5
generated_at: '2026-12-16T12:54:18+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: a348a6c5674017d5efa1
source_anchor: The dataset constructed an evaluation system covering 285 graduate-level
  disciplines and 26,529 professional questions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:18+00:00'
  source_content_hash: a348a6c5674017d5efa1a5cd624fc500f6fb6366c56446de67c998a08ede1ad5
  reading_scope: full_text
---

# SuperGPQA 覆盖 285 学科的知识推理基准

SuperGPQA 由豆包 Seed 与 M-A-P 构建，含 285 个研究生层级学科、26,529 道选择题，平均每题 9.67 个选项，42.33% 需数学计算或形式推理；题目经来源筛选、专家转写及规则、LLM、专家三级质检。团队按统一采样设置评测 51 个模型，DeepSeek-R1 准确率 61.82%，并观察到指令调优提升明显、难题与长尾领域仍有不足。

**阅读价值：**适合分析模型在主流与长尾学科、不同难度和知识召回与推理任务上的差异，并提供公开数据、代码和跨学科比较框架。

**证据与限制：**分数依赖文中零样本或五样本、温度及 token 上限等协议，不能与其他设置直接混比；选择题准确率不等于真实专业工作能力，结果也未提供独立复测。

[原文](https://seed.bytedance.com/en/blog/doubao-seed-team-launched-supergpqa-an-open-source-benchmark-test-set-covering-285-disciplines)
