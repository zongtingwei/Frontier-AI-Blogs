# RETRO：通过从数万亿 token 检索改进语言模型

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-12-08

RETRO 为 Transformer 增加文本检索数据库，覆盖网页、书籍、新闻和代码；最近邻搜索返回相似片段及其后续，模型结合文档级自注意力与片段级交叉注意力预测续文。检索库扩大至2万亿 token 时，语言建模表现持续改善。Pile 实验中，75亿参数 RETRO 在16个数据集中的10个胜过1750亿参数 Jurassic-1，并在9个胜过2800亿参数 Gopher。

### 用途

展示以检索替代单纯扩大参数的路线，可用于研究模型效率、事实性续写、预测可解释性，以及通过修改检索库直接干预输出。

### 证据与限制

结果来自所述 Pile 基准和样例，并非所有数据集均领先，也不能保证生成内容始终真实、切题或安全；安全干预仅被描述为可行途径。

[原文](https://deepmind.google/blog/improving-language-models-by-retrieving-from-trillions-of-tokens)
