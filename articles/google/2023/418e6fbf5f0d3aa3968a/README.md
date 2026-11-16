# I/O FLIP展示生成式AI卡牌游戏制作方法

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-05-10

I/O FLIP是Google I/O 2023推出的AI设计卡牌游戏：玩家选择职业和特殊能力，从生成的12张卡牌中选3张，进行三局两胜并争夺连胜榜。团队基于自有角色设计，用Muse和DreamBooth生成数千张图像，用PaLM API预生成数十万条描述，再结合Flutter、Dart、Firebase和Google Cloud完成界面与机制，并开放源代码。

### 用途

可参考如何将预生成文本、个性化图像资产与游戏工程结合，并通过开源代码研究其架构和玩法实现。

### 证据与限制

卡牌来自预生成文本和图像的组合，并非对任意提示实时生成；文章是演示项目说明，未评价生成质量、安全性或玩家体验。

[原文](https://blog.google/innovation-and-ai/products/google-card-game-io-flip-ai)
