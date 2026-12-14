# Fable 5 生物安全防护改进：大幅减少误判降级

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-07

博客介绍 Anthropic 对 Claude Fable 5 的生物安全分类器进行的更新：通过重写分类器的规则文件（constitution）、更新训练数据并重新训练，使分类器对良性生物学请求的触发大幅减少。官方测试显示，生物学相关的 fallback（请求被转到能力较弱的 Opus 5）减少了约 85%。日常健康与教育类问题（如解读化验结果、理解症状）将获得更多支持，但病毒学、毒理学、分子设计等双重用途的专业生物学和药物研发请求仍会被拦截。

### 用途

帮助用户了解 Fable 5 生物类查询何时可用、何时仍会被降级到 Opus 5；对医疗与教育场景用户的预期管理，以及理解分类器误报/漏报权衡和宪法式规则调优方法具有参考意义。

### 证据与限制

85% 的降级减少数据来自 Anthropic 自报测试，未经第三方验证；双重用途请求仍被拦截，模型当时尚不可用于专业生物学研究与药物研发；博客提及的能力评估与威胁评估结论均为官方自述。

[原文](https://www.anthropic.com/news/improving-fable-5-s-biology-safeguards)
