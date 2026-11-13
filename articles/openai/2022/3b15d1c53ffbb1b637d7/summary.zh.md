---
article_id: 3b15d1c53ffbb1b637d7
source_content_hash: bb57a93e439bf1e0896b9166b4ad9f2bd011b62f98bc94393b06a978b620e324
generated_at: '2026-11-13T15:43:46+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: bb57a93e439bf1e0896b
source_anchor: neighboring pieces of text on the Internet as positive pairs.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:43:45+00:00'
  source_content_hash: bb57a93e439bf1e0896b9166b4ad9f2bd011b62f98bc94393b06a978b620e324
---

# 通过对比预训练学习文本与代码嵌入

报告研究统一的文本与代码嵌入训练方法：分别以GPT和Codex初始化模型，将互联网相邻文本、函数文档字符串与实现配成正例，使用批内负例和双向交叉熵进行大批量对比训练，提取序列结束位置的隐藏状态作为向量，以余弦相似度完成匹配，并通过离线索引支持检索。文本模型规模从3亿扩展至1750亿参数，最大无监督模型在七项线性探针分类任务上的平均准确率为91.8%，相对此前最佳无监督与监督嵌入分别提升4%和1.8%；在MSMARCO、Natural Questions和TriviaQA上的相应检索指标相对此前最佳无监督方法提升23.4%、14.7%和10.6%，经MSMARCO监督微调后，十一项BEIR迁移检索任务平均分达到52.8。代码模型在六种语言、每题一千个候选的CodeSearchNet评测中相对此前最佳结果提升20.8%，但从3亿增至12亿参数未见明显收益；文本模型的句子相似度表现落后于既有方法，且延长训练会使检索与分类改善、句子相似度下降，说明这些能力不能相互替代。

**阅读价值：**可用于设计同时支持文本分类、语义检索和代码搜索的嵌入系统；报告提供了预训练初始化、大批量负例、监督迁移及单向量离线索引的实验依据，也提示选取检查点时应分别验证检索与句子相似度。

**证据与限制：**结果限于报告采用的基准与比较方法，不代表所有任务均领先；BEIR无监督设置下BM25仍取得最佳平均表现。模型选择偏重检索和分类，大批量训练需要大量计算资源；报告讨论了训练语料偏见传播风险，但未提供充分的偏见评估或缓解验证。

[原文](https://arxiv.org/pdf/2201.10005)
