---
article_id: 9a2b74ecfdf163dc39cf
source_content_hash: 71e58cf2c839e4275e98a7e61f667709b235d327e7ead3546da800f4efd230ca
generated_at: '2026-11-13T14:57:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 71e58cf2c839e4275e98
source_anchor: solves 64% of problems on an internal agentic coding evaluation, compared
  to 38%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:57:45+00:00'
  source_content_hash: 71e58cf2c839e4275e98a7e61f667709b235d327e7ead3546da800f4efd230ca
---

# Claude 3.5 Sonnet 系统卡补充报告

报告介绍 Claude 3.5 Sonnet，官方称其在推理、编码与视觉任务上超越当时最强模型 Claude 3 Opus，同时速度更快、成本更低。基准方面，GPQA Diamond 0-shot CoT 为 59.4%，MMLU 5-shot CoT 为 90.4%，HumanEval 为 92.0%，MATH 为 71.1%；视觉方面 MMMU 为 68.3%、MathVista 67.7%、DocVQA 95.2%，在五个视觉基准上超过此前的 Claude 3 系列。内部 agentic 编码评测中，模型基于真实开源 pull request、在无网络沙箱中理解代码库并提交补丁，64% 的问题通过全部测试，Opus 为 38%。安全评测覆盖 CBRN、网络安全与自主能力，设了量化“关注阈值”，未触发 RSP 的 4x 有效算力阈值，被归类为 ASL-2；UK AISI 进行了部署前独立测试，METR 做了自主能力的初步探索。人类偏好评估显示相对 Opus 的胜率在法律 82%、金融与哲学 73%；XSTest 错误拒绝率降至 1.7%（Opus 为 8.3%）。Needle In A Haystack 测试确认 200k token 上下文内平均召回 99.7%。

**阅读价值：**可用于查阅 Claude 3.5 Sonnet 相对 Claude 3 Opus、GPT-4o、Gemini 1.5 Pro 等当时的基准对比数据、内部 agentic 编码评测的设计方法、拒绝率测试结果，以及 Anthropic 当时的 RSP 安全评估流程与 ASL 分级依据。

**证据与限制：**所有结果来自 Anthropic 自报评测，均为发布时点数据；内部 agentic 编码与人类偏好胜率不可直接与外部基准比较；HHH 训练可能导致能力评估低估，报告亦指出 Helpful-only 模型的能力估计可能仍偏低；分类为 ASL-2 是基于报告所列测试的判断，不保证覆盖所有风险。

[原文](https://www-cdn.anthropic.com/fed9cc193a14b84131812372d8d5857f8f304c52/Model_Card_Claude_3_Addendum.pdf)
