---
article_id: ef8b1b75081e06bba7ce
source_content_hash: be5ed95078a91237bd2ea51dd02672013433bf644c32d2ab6c209b2717f03e5a
generated_at: '2026-12-03T02:37:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: be5ed95078a91237bd2e
source_anchor: Our human labelers are able to supervise and evaluate the models quickly,
  despite
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T02:37:40+00:00'
  source_content_hash: be5ed95078a91237bd2ea51dd02672013433bf644c32d2ab6c209b2717f03e5a
  reading_scope: full_text
---

# 基于人类反馈递归摘要整本小说书籍的技术报告

报告提出结合递归任务分解与人类反馈的方法来摘要整本叙事小说：用固定算法把书籍切成小块构建摘要任务树，标注者为叶节点片段写示范摘要（行为克隆，BC），再对模型输出做比较训练奖励模型并用强化学习（RL）微调GPT-3（6B与175B，2048 token上下文）；推断时逐层递归摘要，树通常达高度3，平均约200个叶节点，每层压缩5-10倍。在40本2020年出版的held-out书籍上，175B RL模型平均评分显著优于175B BC基线但仍明显低于人类摘要，约5%的摘要获得6/7 Likert分接近人类水平；在BookSum数据集上175B模型ROUGE超过非oracle基线3-4分，BERTScore显著超过所有基线（含抽取式oracle，0.1821 vs 0.082）；用摘要作输入的零样本UnifiedQA在NarrativeQA上取得有竞争力结果。训练仅用首个子树即可较好泛化到全书任务，比较数据在超过10k示范后边际效率显著高于示范（且收集快约3倍）。报告承认摘要常呈事件罗列、连贯性不足、人物混淆、依赖预训练既有知识，全书摘要错误随深度累积，训练高层节点较困难，模型不应部署在需要高摘要准确性的场景。

**阅读价值：**可用于了解用任务分解+人类反馈训练长文本摘要模型的完整流程、课程设计（first leaves/first subtree/full tree）、RL与BC的标注效率对比数据，以及BookSum和NarrativeQA基准上的具体指标；附录中的失败经验（如full tree训练退步、ADS问题）和标注指南对设计可扩展监督实验有直接参考价值。

**证据与限制：**结果基于当时报告设定：叙事小说训练集与GPT-3预训练数据有重叠可能，BookSum重叠无法排除；摘要质量依赖人工1-7 Likert主观评分，标注者未通读全书，仅评估局部输入质量；模型存在人物混淆、遗漏关键情节、错误利用预训练知识（如用Star Wars设定）等问题；NarrativeQA结果依赖大参数量QA模型，效率低于前人方法；报告未训练端到端单模型，局限性明确说明模型不适合要求高准确性的部署场景。

[原文](https://arxiv.org/pdf/2109.10862)
