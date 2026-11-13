# 通过过程监督改善数学推理

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-05-31

研究比较逐步评价推理的过程监督与只评价最终结果的结果监督，并以 MATH 数据集测试奖励模型。评估时为每道题生成多个候选解，再由奖励模型选出排名最高的答案；官方报告过程监督的最终答对率更高，且候选解越多，优势越明显。文章还发布过程监督数据，并认为逐步反馈有助于鼓励人类认可、较易检查的推理过程。

### 用途

为数学解答筛选和奖励模型训练提供参考，尤其适合比较逐步标注与最终答案标注的收益。

### 证据与限制

实验结论来自数学任务和多候选答案筛选，不能直接推断单次生成效果或跨领域收益；人类认可的推理也不等于完整证明模型已对齐。

[原文](https://openai.com/index/improving-mathematical-reasoning-with-process-supervision)
