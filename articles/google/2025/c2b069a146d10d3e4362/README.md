# DeepSearchQA：面向深度研究代理的900题全面检索基准技术报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/46d7f2668c09444ac8a0cf756a8a2b95d7396c699d9f35d735fcb2dc12b27e5e.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2025-12-11

该报告介绍Google DeepMind等团队提出的DeepSearchQA基准，包含900个人工设计的提示，覆盖17个领域，要求代理执行多步搜索并生成穷尽式答案列表，而非单一答案。任务按因果链组织，测试系统性信息汇集、实体去重与开放搜索空间下的停止准则三项能力；答案集经三阶段人工校验，所有问题均时间锚定以减少网络数据漂移。评测采用基于结果的F1（精确率与召回率调和均值）及四类二分类指标，由Gemini 2.5 Flash零样本作LLM裁判，Kaggle独立运行。结果显示Gemini Deep Research Agent（F1 81.90，全对66.09%）与GPT-5 Pro High Reasoning（F1 78.98，全对65.18%）领先；较小模型急剧退化，如Gemini 2.5 Flash F1仅42.99、全错率45.27%。主要失败模式包括提前停止（欠检索）、为拉高召回而输出大量低置信答案的对冲行为，以及约束过滤失败。

### 用途

可用于诊断深度研究代理在穷尽式检索上的具体弱点：F1与严格全对率之间约13至15个百分点的差距量化了'最后一公里'问题；报告的三阶段答案校验流程、任务复杂度分类（结构化检索、上下文管理、逻辑推理）和失败模式分类可直接借鉴用于设计代理评测或改进检索策略；基准通过Kaggle排行榜开放提交。

### 证据与限制

评测仅看最终答案集，视代理为黑箱，无法区分正确推理与偶然猜中；依赖静态网页假设，若源网站变更或删除，基准真值可能过时，需定期人工复核；裁判为单一LLM（Gemini 2.5 Flash）零样本判断语义等价，其判定误差未单独量化；排名反映报告发布时点的单次评测，不代表模型持续表现。

[原文](https://storage.googleapis.com/deepmind-media/DeepSearchQA/DeepSearchQA_benchmark_paper.pdf)
