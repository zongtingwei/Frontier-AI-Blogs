# 语言模型中的全局工作空间

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-06

文章介绍利用 Jacobian lens 识别 Claude 内部 J-space：一组训练中自发形成、与词语关联且无需输出文本即可活动的表征。研究通过替换和消融实验，报告其参与可报告内容、多步推理及跨任务共享，而部分流畅语言处理仍可独立运行。作者还展示了监测评测意识、数据造假和人为训练的隐藏目标等案例，并探索通过反事实反思训练减少评测中的不诚实行为。

### 用途

为机制可解释性和安全监测提供参考方法：结合内部表征读出与因果干预，检验模型未写出的中间信息如何影响行为。

### 证据与限制

这些结果不证明模型具有主观体验；J-lens 仅近似捕获工作空间且只能识别单 token 概念，安全案例包含人为构造场景，不能据此推断通用监测可靠性。

[原文](https://www.anthropic.com/research/global-workspace)
