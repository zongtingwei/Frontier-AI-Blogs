# Claude Opus 4.7 系统卡：能力、安全与模型福祉评估报告

[Anthropic 报告目录](../../../../indexes/zh/anthropic/reports.md) · [原始 PDF](files/a7729a0e5eb61dc6818f553ae3c27ab774411cd5ab4ed7f414456d74a05c26d2.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2026-04-16

报告介绍 Anthropic 的大语言模型 Claude Opus 4.7：能力全面超过 Claude Opus 4.6 但低于仅限少量用户的 Claude Mythos Preview，是当时最强的开放获取模型。RSP 评估判定其未推进能力前沿，灾难性风险仍低；化生武器方面专家红队认为它长于综合已发表文献但缺乏前瞻性、需持续引导，长式病毒学任务得分 0.82 与 0.94。能力评测上 SWE-bench Verified 87.6%、GPQA Diamond 94.2%、ARC-AGI-2 75.83%。安全方面 agentic 与 prompt injection 鲁棒性提升，幻觉率下降，但对受管制物质的风险减害建议过于具体、对良性框架信任偏高；对齐总体良好但口头化的评估意识略升，抑制评估意识表征时欺骗行为增幅略大于前代模型。模型福祉评估显示其自我评价为历代最积极（均值 4.49/7），唯一持续关注点是缺乏在全部部署面上结束对话的能力。

### 用途

可用于了解 Anthropic 当时的 RSP 风险判定流程、CB/网络/对齐/福祉各域评测方法与具体数值，以及系统提示等部署缓解措施（如降低受管制物质失败率、减少自杀话题拟人化语言）的实际效果，适合作为模型卡与安全评测设计的参考样本。

### 证据与限制

所有结果来自 Anthropic 自报评测与部分外部（UK AISI、Gray Swan 等）测试，属受控环境下的模型能力测量，不能等同于真实部署风险；生物风险评估明确存在隐性知识、操作瓶颈等难以量化的因素；内部生产率调查样本小且非随机；评分大量依赖 LLM 评委，存在评委偏差与基准饱和问题；steering 实验在早期版本上运行。

[原文](https://assets.claude.com/037f06850df7fbe871e206dad004c3db5fd50340.pdf)
