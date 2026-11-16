---
article_id: 52cc4c4f6cf368123b97
source_content_hash: 085fc0d5efadbc478eade66a34567af89f9c50fb729a5e5d7348bcdc0e780363
generated_at: '2026-11-16T15:49:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 085fc0d5efadbc478ead
source_anchor: chain-of-thought prompting is an emergent ability of model scale
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:09+00:00'
  source_content_hash: 085fc0d5efadbc478eade66a34567af89f9c50fb729a5e5d7348bcdc0e780363
  reading_scope: full_text
---

# Chain-of-Thought 提示激发大语言模型推理能力（技术报告）

报告提出 chain-of-thought prompting：在少样本提示的示例中以三元组〈输入, 思维链, 输出〉形式加入自然语言中间推理步骤，无需微调即可激发大模型的推理能力。实验覆盖 GPT-3、LaMDA、PaLM、UL2 20B 和 Codex 五个模型系列，评测算术（GSM8K、SVAMP、ASDiv、AQuA、MAWPS）、常识（CSQA、StrategyQA、BIG-bench 日期与体育理解、SayCan）和符号（末字母拼接、抛硬币）三类推理基准。关键结果包括：仅用八个思维链示例，PaLM 540B 在 GSM8K 上从标准提示的 17.9% 提升到 56.9%，超过当时微调 GPT-3 加验证器的最优水平；思维链对约 100B 参数以下的模型不增益，是随模型规模涌现的能力；消融显示仅输出方程或增加计算量均无法替代自然语言推理步骤；在符号任务上还促进了对更长序列的长度泛化。报告同时指出推理路径不保证正确、大模型服务成本高等限制。

**阅读价值：**可用于理解思维链提示的原始设计、适用条件与边界：适合多步推理任务、大参数量模型和标准提示性能平坦的场景；报告中的消融实验、错误分析和完整示例提示（附录）对设计少样本推理提示有直接参考价值。

**证据与限制：**结果基于当时报告测试的特定模型与基准，使用贪心解码且未微调；思维链推理路径可能错误，报告明确不建议在事实性或真实场景中依赖生成的思维链；小模型上方法反而可能降低性能；部分收益依赖特定模型架构与预训练数据，增益在不同模型间不能完全迁移。

[原文](https://arxiv.org/pdf/2201.11903)
