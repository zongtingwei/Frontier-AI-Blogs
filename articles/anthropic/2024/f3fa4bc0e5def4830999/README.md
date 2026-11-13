# 计算机操作模型的开发过程

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-10-22

文章介绍 Claude 3.5 Sonnet 当时公开测试的计算机操作能力：模型读取截图、判断像素位置，再通过工具移动鼠标和输入文字，并从少量简单软件训练中泛化到其他任务。官方报告其 OSWorld 成绩为14.9%，仍远低于人类约70%至75%的水平，同时讨论提示注入、滥用监测，以及操作缓慢、容易出错和截图遗漏短暂事件等问题。

### 用途

提供从视觉理解到界面操作的研发思路，并帮助开发者识别截图式代理的可靠性瓶颈与安全测试重点。

### 证据与限制

结果对应当时模型和特定评测；ASL-2 属于官方风险评估，不代表不存在操作风险，演示中的泛化也不等于通用软件任务可靠完成。

[原文](https://www.anthropic.com/news/developing-computer-use)
