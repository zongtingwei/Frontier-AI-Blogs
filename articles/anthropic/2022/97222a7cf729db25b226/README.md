# 通过红队测试减少语言模型危害：方法、规模效应与经验

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-08-22

研究比较27亿、130亿和520亿参数规模下四类语言模型的红队测试表现，包括普通模型、提示引导模型、拒绝采样模型和 RLHF 模型。结果显示，RLHF 模型随规模增大更难被成功攻击，其他类型未呈现同样趋势；研究发布38,961次红队攻击数据，并说明测试流程、统计方法与不确定性，涵盖冒犯性语言及更隐蔽的非暴力不道德输出。

### 用途

为设计红队测试、分析不同安全训练方法的规模效应，以及建立可比较的测试规范提供数据和方法参考。

### 证据与限制

结论限于研究所用模型、攻击流程与危害定义；更难被红队攻破不等于没有有害行为，摘要未提供各类攻击的完整成功率。

[原文](https://www.anthropic.com/research/red-teaming-language-models-to-reduce-harms-methods-scaling-behaviors-and-lessons-learned)
