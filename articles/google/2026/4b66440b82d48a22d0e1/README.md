# TranslateGemma：基于 Gemma 3 的开放翻译模型系列

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-01-15

博客介绍基于 Gemma 3 的 TranslateGemma，提供 4B、12B、27B 三种规模，通过人工与 Gemini 合成平行文本进行监督微调，再以多种奖励模型引导强化学习。官方报告，在覆盖55种语言的 WMT24++ 测试中，12B 模型的 MetricX 表现超过 Gemma 3 27B 基线，各语言错误率均下降；Vistra 测试也显示图像内文字翻译有所改善。

### 用途

可作为按移动端、消费级笔记本和云端算力选择翻译模型的参考，也可用于特定语言对或低资源语言的进一步微调研究。

### 证据与限制

结果来自官方基准评测，不能直接代表所有实际翻译场景。额外训练的近500个语言对尚无确认的评测指标；图像翻译改善是在未进行专门多模态微调的条件下报告的。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/translategemma)
