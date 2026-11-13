---
article_id: 9392d88cb27341fba1c0
source_content_hash: 15591eefa3a3f2ff672855126957f1760023404fb47205044c1a94d76f597377
generated_at: '2026-11-13T15:42:27+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 15591eefa3a3f2ff6728
source_anchor: we split documents into three pieces at random
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:42:27+00:00'
  source_content_hash: 15591eefa3a3f2ff672855126957f1760023404fb47205044c1a94d76f597377
---

# FIM：高效训练语言模型补全中间文本

报告研究通过数据重排让因果解码器学习中间补全：将文档随机分为前缀、中间段和后缀，把中间段移至末尾并加入分隔标记，混合普通自回归数据训练，保留所有片段的预测损失，无需为补全改变模型架构；研究在自然语言和代码上分别比较八种规模、参数量从5000万至69亿的模型，主实验均训练1000亿个词元，50%补全数据比例下，常规测试损失及下游基准表现与基线在误差范围内相当。基于HumanEval构造的单行、多行和随机跨度补全测试显示，上下文切块后再变换、字符级随机切分及联合训练PSM与SPM两种排列有助于补全，比例提高至90%仍未见常规能力明显下降，而100%时自回归损失恶化，且困惑度变化不足以反映生成通过率的增益。对已有14亿参数模型的16组微调实验中，仅额外训练500亿词元、采用90%补全比例和原预训练学习率的组合追平直接联合预训练基线，但这些结论限于报告所测任务，自然语言补全仍存在衔接失败、停止困难和重复生成。

**阅读价值：**为代码助手的函数、导入语句和文档字符串补全提供训练设计参考，包括50%至90%的数据变换比例、字符级跨度及PSM与SPM联合训练；也提供基于单元测试的补全评测思路，帮助判断仅观察困惑度是否遗漏实际生成能力差异。

**证据与限制：**报告仅研究单个补全位置，生成正确性的量化评估主要来自HumanEval衍生的Python任务，不能据此认定所有自然语言任务或模型规模均无性能损失；固定训练预算可能使最大模型训练不足。微调成本结论来自特定模型及超参数范围，InCoder对照数值引用其报告而非统一框架复测，提示约束和结束标记感知采样也未完全消除生成失败。

[原文](https://arxiv.org/pdf/2207.14255)
