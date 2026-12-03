---
article_id: 47fc1072e849c2a93c86
source_content_hash: eeef9a1e386db620d007f3c45eab3e84ebb6cd6b56f958c4f39cfff2d8526ced
generated_at: '2026-12-03T02:37:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: eeef9a1e386db620d007
source_anchor: critiques written by our models help humans find flaws in summaries
  that they would have otherwise missed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T02:37:36+00:00'
  source_content_hash: eeef9a1e386db620d007f3c45eab3e84ebb6cd6b56f958c4f39cfff2d8526ced
  reading_scope: full_text
---

# 用自我批评模型辅助人类评估：基于主题式摘要的批评任务技术报告

报告由OpenAI团队撰写，通过行为克隆对大型语言模型进行监督微调，使其联合完成主题式摘要及对应的批评（critique）、可批评性判断、批评有用性判断和改进等任务。训练数据包含超过6,000条主题查询与摘要（基于2,000多篇短故事、Wikipedia和网页文章），并额外构建加法、3-SAT、字母排序、RACE四个有真值标注的合成任务。人工评估实验显示：获得模型批评辅助的标注者比无辅助时多找出约50%的批评，对刻意误导性答案找到预埋缺陷的比例从27±5%升至45±5%；更大模型自我批评更有用，且能利用批评改进自身答案，但改进效果仅在较大规模模型上出现。报告还提出生成器-判别器-批评者（GDC）差距测量框架，发现批评能力相对判别能力的差距（CD gap）未随规模缩小，表明模型仍有未能用语言表达的相关知识。

**阅读价值：**为可扩展监督（scalable oversight）研究提供了实证方法与数据：可直接复用其公开的批评、改进和有用性标注数据集设计AI辅助人类评估实验；GDC差距框架可用于在不实际训练的情况下估计批评信号作为训练信号的潜力；报告的负结果（如naive 2-step debate不优于直接RLHP）对方法选型有参考价值。

**证据与限制：**主题式摘要任务本身对人类不难，缺乏客观真值，评估依赖标注者主观判断，存在误评和吹毛求疵批评的风险；模型仅用监督微调，未做强化学习；正向批评扩展趋势不保证是普遍规律，合成任务上趋势不一致；结果不能直接推广到人类更难评估的真实困难任务。

[原文](https://arxiv.org/pdf/2206.05802)
