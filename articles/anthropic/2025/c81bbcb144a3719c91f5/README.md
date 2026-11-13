# Claude开发者平台推出高级工具使用功能

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-11-24

文章介绍当时以测试版推出的三项功能：Tool Search Tool按需发现和加载工具，Programmatic Tool Calling通过代码编排调用并过滤中间结果，Tool Use Examples用示例补充参数约定。官方报告，在特定复杂研究任务中，程序化调用使平均token用量下降37%；内部复杂参数处理测试中，调用示例将准确率从72%提高至90%。文章建议根据上下文占用、编排复杂度或参数错误等主要瓶颈逐步采用。

### 用途

为多工具代理提供具体架构选择依据：大型工具库采用延迟加载，大量中间数据通过代码聚合，复杂参数用少量代表性示例说明。

### 证据与限制

性能数字来自官方内部测试或特定示例，不能直接推广到任意工具库。搜索与代码执行会增加步骤，示例会占用token，小型工具集和简单查询未必受益。

[原文](https://www.anthropic.com/research/advanced-tool-use)
