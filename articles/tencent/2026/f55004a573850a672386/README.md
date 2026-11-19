# 腾讯开源 Tencent Hy4 preview：770B 总参数、49B 激活参数的大语言模型

[腾讯混元 博客索引](../../../../indexes/zh/tencent/README.md) · [按年份浏览](../../../../indexes/zh/tencent/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-28

腾讯发布并开源 Tencent Hy4 preview，该模型总参数 770B、激活参数 49B，上下文窗口超过 1M tokens，面向编码、办公和科研等实际生产力任务。腾讯内部盲测中，163 名专家对 203 项工程任务评分，Hy4 preview 平均 2.99/4.00，略高于 GLM-5.3（2.92）和 Kimi K3（2.94）。模型还参与了自身训练方法、数据策略与算子的自动化优化，并对推理系统进行算子融合等优化，端到端吞吐较基线提升 31.8%。API 定价为输入每百万 tokens 0.834 美元、输出 2.501 美元、缓存命中 0.042 美元。

### 用途

了解 Hy4 preview 的参数规模、上下文长度、能力范围、API 定价及获取方式（开源、WorkBuddy、CodeBuddy、腾讯云 TokenHub、OpenRouter 等），便于评估是否在编码、办公自动化、游戏原型生成和科研场景中试用。

### 证据与限制

主要能力数据来自腾讯自报：盲评为腾讯内部评测，吞吐提升 31.8% 为企业自报的推理优化结果，均缺独立第三方验证；'顶级开源模型梯队'的定位未附具体公开基准数据；游戏原型生成、科研求解等能力描述为官方宣称，未附详细评测细节。

[原文](https://www.tencent.com/tencent-releases-and-open-sources-tencent-hy4-preview)
