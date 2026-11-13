---
article_id: 8cec42a82018e48a29d9
source_content_hash: 6d4ce1a0b81e704e97f1d9b97e4f4f7316c09c1330806cce8ec7b23dd42d4f59
generated_at: '2026-11-13T15:38:55+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 6d4ce1a0b81e704e97f1
source_anchor: At 175B parameters, instruction following decreases the bias score
  by ∼43%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:38:55+00:00'
  source_content_hash: 6d4ce1a0b81e704e97f1d9b97e4f4f7316c09c1330806cce8ec7b23dd42d4f59
---

# 大型语言模型道德自我纠正能力评估报告

报告研究经过人类反馈强化学习（RLHF）的对话模型能否根据自然语言要求减少偏见，比较8.1亿至1750亿参数模型及50至1000步训练，在BBQ社会刻板印象问答、Winogender职业性别代词和改编的法学院课程录取场景中，对照直接回答、加入去偏指令及进一步生成思维链三种条件。作者在所测模型中观察到约220亿参数开始出现自我纠正能力：1750亿参数模型经800步训练后，在BBQ模糊语境中的总体偏见分数因指令下降约43%，加入思维链后下降约84%；职业代词实验中，提示可使女性代词概率与职业性别统计的相关性接近零或一，而增加RLHF训练对此相关性的影响不明显。录取实验固定其他信息、仅改变种族来比较建议录取概率，1750亿参数模型在指令条件约600步、加入思维链条件约200步时达到报告所测的群体平等，但继续训练会转为偏向黑人学生，说明可引导性不等于稳定公平，且结论仅来自美国英语语境下的有限基准。

**阅读价值：**为偏见评估提供联合考察模型规模、RLHF训练量和提示方式的实验框架；可参考其反事实比较方法，同时检查偏见下降、过度纠正与任务准确率，避免仅凭单个相关系数判断公平性。

**证据与限制：**这些结果衡量特定提示下的输出变化，不能证明模型具备普遍道德判断或实际减少社会伤害。录取实验仅比较黑人与白人，无法覆盖隐性或多维歧视，也不支持将模型用于真实录取决策；提示敏感性未经系统测试，较多RLHF训练可能降低输出多样性并使相关性估计变得嘈杂，跨语言与文化泛化未验证。

[原文](https://arxiv.org/pdf/2302.07459)
