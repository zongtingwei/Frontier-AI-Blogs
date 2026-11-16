# FunSearch 用大语言模型搜索数学发现与算法

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-12-14

FunSearch 将生成代码的预训练大语言模型与自动评估器组成进化循环，保留高分、简洁且可解释的程序，以抑制幻觉。它在部分 cap set 设置中找到当时最大集合，博客称其为20年来最大增幅；在在线装箱任务中，生成的定制启发式比既有方法用更少箱子。2024年12月的 arXiv 报告进一步探索人类编写代码骨架、模型进化引导函数，并提及 Gemini 1.5 Flash 和贝叶斯优化应用。

### 用途

适合有可自动评分器、需输出可检查程序的数学与组合优化问题，也可参考其人机分工方式改造启发式算法。

### 证据与限制

结果限于博客所述问题和设置，工业部署收益仍是潜在设想；竞赛编程更新是 arXiv 报告，近似求解表现不能外推为所有科学或工程任务均能发现新知识。

[原文](https://deepmind.google/blog/funsearch-making-new-discoveries-in-mathematical-sciences-using-large-language-models)
