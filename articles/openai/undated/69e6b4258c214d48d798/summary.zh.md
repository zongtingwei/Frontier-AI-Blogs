---
article_id: 69e6b4258c214d48d798
source_content_hash: c421f568935ae1ce75c81a1fcaeccb035b643118be48d7bb0a85d5d32edf742d
generated_at: '2026-11-13T15:10:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c421f568935ae1ce75c8
source_anchor: The highest-scoring system, GPT-5.4 in ChatGPT for Clinicians, outperforms
  base GPT-5.4
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:10:17+00:00'
  source_content_hash: c421f568935ae1ce75c81a1fcaeccb035b643118be48d7bb0a85d5d32edf742d
---

# HealthBench Professional：基于真实临床医生对话的大语言模型评测基准技术报告

报告介绍 HealthBench Professional，一个开放、基于医生撰写评分准则（rubric）的基准，评测模型在临床医生真实 ChatGPT 任务上的表现，涵盖三类用例：care consult、写作与文档、医学研究。525 个最终示例从 15,079 个候选中选出，全部来自医生测试 ChatGPT for Clinicians 的对话，经三阶段医生审核裁定（每例至少三名医生参与），约三分之一来自红队对抗测试，困难示例按难度分层抽样被加权约 3.5 倍（good faith 困难任务约 8 倍）。评分采用 GPT-5.4 低推理档作为 grader，并做基于答案长度的调整（每 500 字符约 0.0147 分），每例配有无时间限制、专科匹配、可上网的医生写作参考答案。主要结果：GPT-5.4 in ChatGPT for Clinicians 总分 59.0，高于医生基线 43.7（p=3.7×10⁻¹⁰）和裸 GPT-5.4 的 48.1（p=1.3×10⁻⁷），在写作与文档（64.1 vs 医生 32.1）和红队困难切片（55.8 vs 医生 30.0、GPT-5.4 26.2）优势最明显；提高推理档平均提升约 3.3 分（GPT-5.4 低到 xhigh 提升 5.6–7.3 分）。

**阅读价值：**可用于了解该基准的数据构建流程（医生三阶段审核、难度分层抽样、长度调整评分）、各前沿模型与医生基线的对比结果，以及复现或扩展健康类评测的设计参考；报告还公开了数据集下载地址、字段结构和防污染 canary 字符串。

**证据与限制：**困难示例被显著上采样且主要以 OpenAI 模型（尤其 GPT-5.4）为难度参照，绝对分数不能代表真实常规使用中的表现率，与实际临床效果无直接因果关系；未覆盖 EHR 集成工作流和机构特定约束；OpenAI 模型对比其他厂商模型时可能因数据来源和抽样偏置而有利；结果为模型评测，非临床结局证据；报告建议部署机构自行做部署前评估与部署后监测。

[原文](https://cdn.openai.com/dd128428-0184-4e25-b155-3a7686c7d744/HealthBench-Professional.pdf)
