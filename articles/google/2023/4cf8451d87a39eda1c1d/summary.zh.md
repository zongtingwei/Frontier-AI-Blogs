---
article_id: 4cf8451d87a39eda1c1d
source_content_hash: 9b6627712749cbc217510acea677ac8a6c55f8b0f8dc7484966cf34779cdc0c7
generated_at: '2026-11-16T15:43:55+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9b6627712749cbc21751
source_anchor: AlphaCode 2 solves 43% of problems within 10 attempts, close to twice
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:54+00:00'
  source_content_hash: 9b6627712749cbc217510acea677ac8a6c55f8b0f8dc7484966cf34779cdc0c7
  reading_scope: full_text
---

# AlphaCode 2 技术报告：基于 Gemini 的竞赛编程系统

报告介绍 AlphaCode 2，一个由 Gemini Pro 驱动的竞赛编程系统，包含策略模型、大规模采样、过滤、聚类和评分模型五个部分。系统对每个问题采样至多一百万个 C++ 代码样本，先执行公开测试过滤掉约95%无效样本，再通过专门模型生成新测试输入、按运行行为聚类，最后用第二个微调的 Gemini Pro 评分模型从10个最大簇中各选出一个候选，共提交最多10个解。策略模型以 GOLD 为目标，先在含约1.5万道题和3000万条人类代码样本的更新版 CodeContests 数据集上微调，再在更高质量数据集上继续微调。在 Codeforces 平台12场有8000余名参赛者的比赛中（共77题），AlphaCode 2 解出43%的题目，约为原 AlphaCode（25%）的1.7倍，估计达到85百分位，表现最好的两场比赛超过99.5%参赛者；达到原系统百万样本水平只需约100个样本，样本效率提升约10000倍。报告指出系统依赖大量试错和过滤，成本高，难以大规模运行；若加入人类指定的额外过滤条件可超过90百分位。

**阅读价值：**了解竞赛级代码生成系统的完整流水线设计：微调策略、百万级采样预算分配、基于执行行为的聚类与评分重排方法，以及样本量与解题率的对数线性关系，可为代码生成、采样搜索与候选重排相关工程提供参考。

**证据与限制：**评测仅覆盖 Codeforces 12场比赛的77道题，排名为作者基于归一化分数和模拟时间罚项的估计而非官方名次；系统未在一般指令式编程任务上验证，且报告自述成本过高、依赖过滤机制，Gemini Ultra 作为基座的推测未经实验证实。

[原文](https://storage.googleapis.com/deepmind-media/AlphaCode2/AlphaCode2_Tech_Report.pdf)
