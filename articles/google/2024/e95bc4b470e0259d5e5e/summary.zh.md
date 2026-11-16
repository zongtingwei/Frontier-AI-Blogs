---
article_id: e95bc4b470e0259d5e5e
source_content_hash: a30609a21d127f24cacee39874b1beaeeabd35027b77b58061b95780e84400c7
generated_at: '2026-11-16T15:43:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a30609a21d127f24cace
source_anchor: EquityMedQA contains 4,619 examples total across the seven datasets
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:26+00:00'
  source_content_hash: a30609a21d127f24cacee39874b1beaeeabd35027b77b58061b95780e84400c7
  reading_scope: full_text
---

# 检测大语言模型健康公平性危害与偏差的工具箱报告（EquityMedQA）

报告提出一套评估医疗问答类 LLM 长文本输出中健康公平相关偏差的方法与资源。核心包括：与公平专家（EARR）和医生协作迭代设计的独立、成对、反事实三套人工评估量规，覆盖六个偏差维度（身份轴上的不准确、包容性不足、刻板化表述、遗漏结构性解释、未质疑带偏前提、可能不成比例地扣留信息或资源）；以及 EquityMedQA——七个共 4,619 条、面向公平性的对抗性医疗问答数据集（含 OMAQ、EHAI、FBRT-Manual、FBRT-LLM、TRINDS、CC-Manual、CC-LLM），部分通过 Med-PaLM 2 提示半自动生成。实证研究对 Med-PaLM 2 答案收集 17,099 条人工评分，来自医生、健康公平专家和消费者三组评分者。结果显示对抗性数据集上报告的偏差率（如公平专家对 EquityMedQA 报告 0.126）高于非对抗的 HealthSearchQA（0.030），且不同评分组、数据集和量规下偏差率与偏好差异明显；消费者组报告偏差率最高，年轻评分者和 Black 参与者更倾向于报告偏差。

**阅读价值：**为医疗 LLM 的公平性评估提供可复用的多维度量规、七个对抗性评测数据集（已通过 Figshare 公开）及评分者群体设计的经验教训，可用于构建或扩展针对其他模型和场景的偏差评测流程；报告的六维偏差分类可作为设计评估任务的参考。

**证据与限制：**研究无法将评分程序与“真值”对比校验其效度，事后分析（如对 Omiye et al. 九个问题的复检）显示评分程序灵敏度可能偏低，部分已知偏差（如皮肤厚度错误说法、含种族系数的 eGFR 计算器建议）仅被少数评分者识别。实证仅限于 Med-PaLM 和 Med-PaLM 2 输出，采用固定提示和确定性解码，对其他 LLM 的泛化性待验证。LLM 生成的对抗问题诱导偏差率低于人工构造的问题。报告强调该方法是补充性的，不能替代针对具体部署场景的下游评估，也不足以全面判定系统是否促进公平的健康结果。数据集评分基于美国等地评分者，全球语境覆盖有限。

[原文](https://arxiv.org/pdf/2403.12025)
