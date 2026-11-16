# Google 解释 Gemini 人物图像错误及暂停整改原因

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-02-23

博客承认 Gemini 基于 Imagen 2 的人物图像生成功能产生了不准确甚至冒犯性的结果，因此当时暂停人物图像生成。官方将问题归因于两方面：追求人物多样性的调优未区分应遵循特定人物或历史语境的请求，模型又过度谨慎，将部分无害提示误判为敏感而拒答；恢复前计划改进并开展广泛测试。

### 用途

可作为分析生成式产品中多样性调优、语境准确性与过度拒答相互影响的案例，也可参考其故障说明与暂停整改方式。

### 证据与限制

这是官方原因说明，未提供独立技术审计、错误率或整改后验证结果。文章明确指出 Gemini 在时事、动态新闻和争议话题上可能不可靠，核查功能不能保证杜绝错误或冒犯性输出。

[原文](https://blog.google/products-and-platforms/products/gemini/gemini-image-generation-issue)
