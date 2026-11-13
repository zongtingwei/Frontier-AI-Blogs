---
article_id: 0c2202271521231ffbab
source_content_hash: 99f20b4b567bd7981a99ec816809dbfed8b2e95efb67fc1b8c398f758e43776a
generated_at: '2026-11-13T15:27:16+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 99f20b4b567bd7981a99
source_anchor: Across all conditions, longer reasoning and action sequences increase
  error-incoherence.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:27:16+00:00'
  source_content_hash: 99f20b4b567bd7981a99ec816809dbfed8b2e95efb67fc1b8c398f758e43776a
---

# AI 的不一致失败：模型规模、任务复杂度与错误偏差—方差分解

报告将固定模型在输入上下文与输出采样随机性下的误差分解为偏差平方和方差，以方差占总误差的比例定义“错误不一致性”，在 GPQA、MMLU、SWE-Bench Verified、安全自述问答及合成优化任务上评估，多数设置每题采样至少30次，分别使用答案概率、单元测试通过向量和开放回答的文本嵌入衡量表现。结果显示，自然产生的较长推理或行动序列通常对应更高的不一致性，同题按长度中位数分组后仍观察到这一关系；Qwen3 扩大规模后总体表现改善，简单题的不一致性下降，最难题则呈带噪声的上升趋势，而模拟二次函数优化器的实验中，大模型的偏差下降快于方差，说明总误差降低可以伴随方差占比增加。干预实验中，增加推理预算改善准确率，但仅部分模型的不一致性略降，o4-mini 在 GPQA 上平均多次回答概率后，Brier 方差约按集成规模的倒数下降且偏差基本不变；这些结果支持分别评估系统性错误与随机失败，但尚不能证明长推理导致不一致，也不能排除目标设定错误带来的风险。

**阅读价值：**为长程智能体评测提供准确率之外的诊断方法：重复运行同一任务，分别记录偏差、方差及其占比，并按任务难度、行动长度和推理预算比较，可作为选择集成与纠错策略的研究参考。

**证据与限制：**推理长度只是复杂度代理，报告未验证不一致性增长的具体机制；规模效应依赖模型、任务和指标，Llama3 在 MMLU 上存在例外。安全问答测量自述，开放回答仅测嵌入方差，不能直接识别真实目标或危险行为；30次采样的稳定性主要针对整体估计。合成优化与小样本主观调查不能直接外推现实风险，且真实环境中的不可逆行动限制了集成方法的适用性。

[原文](https://arxiv.org/pdf/2601.23045)
