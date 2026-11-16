---
article_id: 467a71bde20b94afd467
source_content_hash: 26765ddea94ec9e03beae1b2f8a8b28303ab2ccecffc8af9ada1976e97bf15db
generated_at: '2026-11-16T08:44:06+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 26765ddea94ec9e03bea
source_anchor: Seed-Coder, a family of open-source code models of 8B size trained
  on the pipeline
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:44:06+00:00'
  source_content_hash: 26765ddea94ec9e03beae1b2f8a8b28303ab2ccecffc8af9ada1976e97bf15db
  reading_scope: full_text
---

# Seed-Coder 开源：基于 LLM 的代码预训练数据构建流水线

字节跳动 Seed 团队介绍以模型为中心的代码数据流水线：用 LLM 从可读性、模块化、清晰性、可复用性四个维度评分和过滤代码，并用微调的 1.3B Llama 2 结构小模型作为高效质量评分器，构建了共 6 万亿 token 的代码预训练语料，减少人工规则依赖。基于该流水线训练并开源了 8B 系列的 Seed-Coder（base、instruct、reasoning 三个版本，MIT 许可），官方报告其在代码生成、补全等任务上达到同类开源模型的先进水平，SWE-bench Verified 解决率 19.2%，Codeforces ELO 1,553。

**阅读价值：**可用于了解代码预训练数据的 LLM 自动过滤与评分方法、后训练（SFT、偏好优化、LongCoT 强化学习）数据配方细节；模型权重、数据构建流程和技术报告均已公开，适合复现或借鉴小规模代码模型的训练路线。

**证据与限制：**评测结果为官方自报成绩，需以技术报告为准；博客说明 Seed-Coder 仅用 6 万亿 token 代码数据训练，通用自然语言理解和宽任务能力弱于 Qwen3 等预训练 36 万亿 token 的通用模型；SWE-bench 和竞赛成绩反映当时评测，不代表模型后续状态。

[原文](https://seed.bytedance.com/en/blog/seed-coder-open-sourced-llm-based-code-data-building-method-validated)
