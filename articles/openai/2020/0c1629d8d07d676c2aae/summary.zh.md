---
article_id: 0c1629d8d07d676c2aae
source_content_hash: f2e9ab18111a16202cff21087d6da233e783691bcf096e78beb11e3efb8837a5
generated_at: '2026-11-13T15:08:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f2e9ab18111a16202cff
source_anchor: we train GPT-3, an autoregressive language model with 175 billion parameters
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:54+00:00'
  source_content_hash: f2e9ab18111a16202cff21087d6da233e783691bcf096e78beb11e3efb8837a5
---

# GPT-3 技术报告：语言模型作为少样本学习者

报告介绍 GPT-3，一个 1750 亿参数的自回归语言模型，比此前最大的非稀疏语言模型大 10 倍，共训练 8 个不同规模版本（125M 至 175B），每模型训练 3000 亿 token，数据以过滤后的 Common Crawl 为主（60%），辅以 WebText2、Books1、Books2 和 Wikipedia。评测在 zero-shot、one-shot 和 few-shot 三种设置下进行，不做任何梯度更新或微调，任务仅通过文本交互和上下文示例指定。关键结果：TriviaQA few-shot 达 71.2%（closed-book 设定下的最优）；LAMBADA few-shot 86.4%（提升 18%）；CoQA few-shot 85.0 F1；2 位加法 few-shot 100% 准确；人工评估者识别 175B 模型生成的约 200 词新闻文章的准确率仅约 52%，接近随机水平。报告还系统分析了训练数据与测试集的数据污染问题，对 PIQA 和 Winograd 结果标注星号，并讨论了性别、种族、宗教偏见及能耗。弱项包括自然语言推理（ANLI）、WiC、部分阅读理解任务和从英语译出方向。

**阅读价值：**理解少样本/上下文学习范式的原始实验设计、评测方法（K 值选择、多选题似然归一化）和各任务详细数据，可用于研究模型规模与 in-context 能力的关系、数据污染分析方法，以及合成文本检测的基线数据。

**证据与限制：**报告未对 GPT-3 做微调实验，留作后续工作；数据污染分析因过滤 bug 无法完全去除重叠，PIQA、Winograd 结果标注星号；若干语言建模基准因几乎完全重叠而被排除；few-shot 中的算术和单词操作任务为合成任务，难度有限；模型推理成本高，报告建议蒸馏作为可能方向；偏见分析为初步性质，仅覆盖性别、种族、宗教三类维度。

[原文](https://arxiv.org/pdf/2005.14165)
