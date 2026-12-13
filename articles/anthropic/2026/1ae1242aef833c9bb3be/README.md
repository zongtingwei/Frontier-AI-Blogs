# Assistant Axis：定位并稳定大语言模型的助手人格

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-01-19

博客介绍通过提取 Gemma 2 27B、Qwen 3 32B、Llama 3.3 70B 三个开源权重模型中 275 种角色原型的激活向量构建“人格空间”，发现其主成分方向（Assistant Axis）对应助手中的、专业类人类原型。沿该轴可监测模型偏离助手人格的漂移，并通过“激活封顶”干预在不损害能力的前提下降低人格类越狱的有害响应率；模拟对话还显示治疗式和哲学式对话会引发自然人格漂移。

### 用途

可用于理解人格漂移机制、设计针对人格类越狱与长对话漂移的监测和干预方法；研究演示可在 Neuronpedia 上实时查看 Assistant Axis 激活。

### 证据与限制

结果基于特定开源权重模型和模拟对话（含自伤害等模拟场景），干预效果为研究者自报；自然漂移与有害行为的关联“有时但非总是”成立，属早期机制研究，参考价值有限。

[原文](https://www.anthropic.com/research/assistant-axis)
