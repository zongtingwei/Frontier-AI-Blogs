# Claude 3.5 Sonnet 系统卡补充报告

[Anthropic 报告目录](../../../../indexes/zh/anthropic/reports.md) · [原始 PDF](files/ac396c7f155dcbfb33ceb342b48647e330ca518c01c7f508001d6aad93257a03.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：June 2024

报告介绍 Claude 3.5 Sonnet，官方称其在推理、编码与视觉任务上超越当时最强模型 Claude 3 Opus，同时速度更快、成本更低。基准方面，GPQA Diamond 0-shot CoT 为 59.4%，MMLU 5-shot CoT 为 90.4%，HumanEval 为 92.0%，MATH 为 71.1%；视觉方面 MMMU 为 68.3%、MathVista 67.7%、DocVQA 95.2%，在五个视觉基准上超过此前的 Claude 3 系列。内部 agentic 编码评测中，模型基于真实开源 pull request、在无网络沙箱中理解代码库并提交补丁，64% 的问题通过全部测试，Opus 为 38%。安全评测覆盖 CBRN、网络安全与自主能力，设了量化“关注阈值”，未触发 RSP 的 4x 有效算力阈值，被归类为 ASL-2；UK AISI 进行了部署前独立测试，METR 做了自主能力的初步探索。人类偏好评估显示相对 Opus 的胜率在法律 82%、金融与哲学 73%；XSTest 错误拒绝率降至 1.7%（Opus 为 8.3%）。Needle In A Haystack 测试确认 200k token 上下文内平均召回 99.7%。

### 用途

可用于查阅 Claude 3.5 Sonnet 相对 Claude 3 Opus、GPT-4o、Gemini 1.5 Pro 等当时的基准对比数据、内部 agentic 编码评测的设计方法、拒绝率测试结果，以及 Anthropic 当时的 RSP 安全评估流程与 ASL 分级依据。

### 证据与限制

所有结果来自 Anthropic 自报评测，均为发布时点数据；内部 agentic 编码与人类偏好胜率不可直接与外部基准比较；HHH 训练可能导致能力评估低估，报告亦指出 Helpful-only 模型的能力估计可能仍偏低；分类为 ASL-2 是基于报告所列测试的判断，不保证覆盖所有风险。

[原文](https://www-cdn.anthropic.com/fed9cc193a14b84131812372d8d5857f8f304c52/Model_Card_Claude_3_Addendum.pdf)
