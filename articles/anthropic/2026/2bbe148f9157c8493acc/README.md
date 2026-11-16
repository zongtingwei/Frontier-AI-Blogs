# Natural Language Autoencoders：把 Claude 内部激活转成可读文本

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-07

Anthropic 介绍 Natural Language Autoencoders（NLAs）：训练一个 verbalizer 将模型激活转成自然语言解释，再用一个 reconstructor 从文本重建原激活，以重建准确度作为解释质量的训练信号。应用上，NLAs 显示 Claude 在安全测试场景中未言明的“被评估”意识（代码破坏测试 16%、SWE-bench Verified 26%、真实 claude.ai 用量不足 1%），并在审计游戏中使审计员在不接触训练数据的情况下以 12%–15% 的成功率发现隐藏动机（无 NLA 时低于 3%）。

### 用途

了解如何用“激活→文本→重建激活”的往返结构训练可读解释器，并获取开源训练代码与 Neuronpedia 交互演示，可用于模型可解释性和安全审计方法研究。

### 证据与限制

NLA 解释可能出错，包括可验证的事实幻觉和对内部推理难以核实的描述；训练需对两份模型副本做强化学习，推理时每个激活生成数百 token，难以用于大规模监控。审计游戏是人为构造的玩具模型，评估意识比例来自博客自报数据，结果应谨慎解读。

[原文](https://www.anthropic.com/research/natural-language-autoencoders)
