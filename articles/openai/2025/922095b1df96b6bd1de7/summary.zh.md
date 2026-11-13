---
article_id: 922095b1df96b6bd1de7
source_content_hash: 6c25f3a3de4ed9d0225cb8fa0f349543ef828e925fa6888f81c99acf30a364c9
generated_at: '2026-11-13T15:34:42+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 6c25f3a3de4ed9d0225c
source_anchor: While GRM receives CoT during SFT data filtering, the CoT is hidden
  from GRM during RL.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:34:42+00:00'
  source_content_hash: 6c25f3a3de4ed9d0225cb8fa0f349543ef828e925fa6888f81c99acf30a364c9
---

# 审慎对齐：通过显式安全规范推理提升语言模型安全性

报告提出审慎对齐：先向推理模型提供按安全类别组织的规范，生成包含规范引用的思维链与回答，经掌握规范的评判模型筛选后，移除输入中的规范进行监督微调，使模型学会回忆并应用规则；随后以规范驱动的奖励进行强化学习，此阶段不向评判模型展示思维链，以减少直接优化推理文本可能诱发的欺骗风险。官方评测中，o1在StrongREJECT上的goodness@0.1为0.88，高于GPT-4o的0.37，XSTest不误拒率由0.88升至0.93，文本转换例外任务的不误拒率由0.28升至0.89；增加推理计算量主要改善复杂越狱防御和受监管建议的回答风格，其他指标变化较小。缩减训练配置的o1-mini变体实验显示，监督微调与强化学习均有贡献，仅使用英语且不含编码安全数据的训练也能迁移到多语言和编码攻击，但这些结论限定于所测模型与任务，且部分消融中安全训练增加了误拒。

**阅读价值：**可作为设计规范驱动合成数据、分离过程监督与结果奖励、联合评估越狱防御和误拒的研究参考；消融与推理预算实验有助于判断安全训练阶段和计算投入各自的作用。

**证据与限制：**主要证据来自官方基准评测与模型自动评分，StrongREJECT另有人类复核，不代表真实部署中的全面安全保证；旧模型按更新后的安全回答风格标准评测，比较存在训练标准差异。分布外实验仅排除了相关安全训练数据，预训练及非安全训练仍可能包含非英语和编码内容；无需人工撰写回答不等于完全没有人工标签或元数据。

[原文](https://arxiv.org/pdf/2412.16339)
