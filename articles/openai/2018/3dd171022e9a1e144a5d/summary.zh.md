---
article_id: 3dd171022e9a1e144a5d
source_content_hash: c770b39727a90684597b6783a5b05bc352db15a98f7c3ac49297e94f2ca6b9fa
generated_at: '2026-11-13T15:44:45+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: c770b39727a90684597b
source_anchor: We observe a compositional syntactic structure emerging in
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:45+00:00'
  source_content_hash: c770b39727a90684597b6783a5b05bc352db15a98f7c3ac49297e94f2ca6b9fa
---

# 多智能体协作中具备环境指代与组合结构的语言涌现

报告在二维物理模拟环境中研究协作需求如何促成组合语言：智能体共享策略和奖励，各自持有其他成员不可见的目标，通过移动、注视及离散符号交流完成任务，不使用人类语料或预先指定符号含义。方法将智能体和环境动力学构建为可微系统，以时间反向传播联合学习动作与通信，使用Gumbel-Softmax处理离散符号，并通过共享模块、循环记忆和池化适配不同数量的成员与地标；辅助目标预测奖励帮助训练，基于Dirichlet过程的词汇惩罚则在20个候选符号内鼓励复用较小词汇表。实验形成了分别表示动作、地标颜色和成员身份的符号，语境已明确的信息会被省略，有通信时测试物理奖励为−0.392，无通信基线为−0.920；部分未见配置下出现忽略新颜色干扰物、趋向同色地标中心等行为，而关闭符号通信后，智能体随可用感知能力改用注视指向、带路或直接推动，说明交流策略受到环境与行动条件影响。

**阅读价值：**可用于设计多智能体通信研究中的任务、通信成本及词汇约束，并参考其对符号含义、组合复用、环境变化和非语言协作的分项观察方式。

**证据与限制：**结果限于简化的合作模拟和少量动作类别，依赖可微动力学及结构化观测。组合性受到词汇惩罚、多任务训练等设计引导；未见配置的泛化主要为行为示例，未证明人类语言理解、与人协作能力或普遍的语言起源机制。

[原文](https://arxiv.org/pdf/1703.04908)
