# 腾讯 Hy 团队 Reddit AMA：Hy4 与 Hy4 flash 开发问答

[腾讯混元 博客索引](../../../../indexes/zh/tencent/README.md) · [按年份浏览](../../../../indexes/zh/tencent/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-27

腾讯 Hy 团队在开源 Hy4 和 Hy4 flash 权重后，于 11 月 21 日在 Reddit r/LocalLLaMA 举办两小时 AMA，收到 300 多条评论。团队介绍称 Hy4 为通用模型、仍有较大提升空间（尤其后训练和大规模 RL），并计划训练更大模型；架构上曾权衡 GQA 与 MLA，最终借助 DSA 降低 MLA 解码计算强度后选用 MLA；Hy4 flash 通过 RL 缩短思维链，Hy4 的长 CoT 则被用于蒸馏。团队还提到最难的后训练问题是 overthinking，最大挑战是环境设计缺口导致的 reward hacking，网络安全训练只覆盖防御性任务以避免过度拒绝。

### 用途

了解 Hy4 的架构决策（MLA+DSA）、RL 训练难点、模型定位与后续计划，以及团队对开源、安全调优和模型自用情况的官方第一手回答，可帮助开源社区用户选择和部署这两款模型。

### 证据与限制

内容为团队成员在 AMA 中的口头回答，属主观陈述和计划性表述，未附基准数据或技术报告佐证；RSI 能力描述为早期阶段，未来产品计划不代表已发布功能。

[原文](https://www.tencent.com/inside-hy4-tencents-ai-team-answers-reddits-questions)
