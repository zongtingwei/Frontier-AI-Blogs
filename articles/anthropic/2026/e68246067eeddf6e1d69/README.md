# Claude 文本水印的工作原理

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-14

文章介绍 Anthropic 当时计划为 Claude 推行的文本水印：采用 SynthID-Text 的一种实现，以密钥和前文改变选词随机性的来源，使文本呈现可统计检测的模式，而不添加隐藏字符或额外词元。官方称内部测试未发现质量影响，水印不包含用户身份信息，并介绍了面向合资格组织的检测 API 私有预览。支持文件另通过 C2PA 元数据记录 Claude 的参与。

### 用途

帮助区分文本水印、一般 AI 文本检测和文件来源凭证，并理解概率性来源判断为何不等于作者身份或所有权证明。

### 证据与限制

只能判断 Claude 可能参与，不能证明文本由人类写成或识别其他模型。短文本、事实密集内容和轻度校对较难检测，完整改写可消除水印；质量结论主要来自官方测试及文中转述。

[原文](https://www.anthropic.com/news/claude-text-watermark)
