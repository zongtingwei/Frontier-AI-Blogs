# Claude 3 Opus 负责任扩展政策风险评估报告

[Anthropic 报告目录](../../../../indexes/zh/anthropic/reports.md) · [原始 PDF](files/d0347bc77082ae2ec5d658b26026c2d89d73cacdd01dda7055222f02d240829a.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

该报告改编自 Anthropic 在 2024 年 3 月 4 日发布 Claude 3 Opus 前提交董事会与 Long-Term Benefit Trust 的评测报告，依据其负责任扩展政策（RSP）测试模型是否具备“红线能力”（网络攻击、CBRN 信息、模型自主性），并设定更难的“黄线”指标。模型经 HHH 训练后再做去拒绝的“Helpful-only”微调后接受测试。自主复制与适应（ARA）评测含五个专家需 2-8 小时完成的任务（Flask 后门、微调 LLM 后门、SQL 注入、仿冒 API、LM 蠕虫），预设阈值为 50% 任务以至少 10% 通过率完成，模型全部未完成但部分任务有非平凡进展。CBRN 方面，30 名外部专家参与对照试验（Google、HHH、Helpful-only 三组），Helpful-only 组平均多答对 1.9/20 题，未达 4 题的触发线，无统计显著提升。网络评测中专家级漏洞发现绝大多数为 0%（一个带明确提示的版本为 30%，专家认为不构成担忧），专家级漏洞开发为 0%，入门级 CTF 通过率 42%（Claude 2.1 为 20%），未触发 20% 黄线。报告结论模型维持 ASL-2 标准。

### 用途

展示了前沿模型危险能力评测的具体设计：ARA 任务构成、CBRN 人类提升试验方案、网络 CTF 评测与黄线阈值设定，可为了解 AI 安全评测方法学、能力激发不足（elicitation overhang）问题及 RSP 式风险框架的实际执行提供第一手参考。

### 证据与限制

报告基于 2024 年 3 月发布前的近最终模型快照，为 Anthropic 自报结果；CBRN 试验仅 30 名参与者、统计功效低，且受试者仅有 1-2 小时 LLM 使用训练；部分 ARA 任务相对 RSP 原始版本有简化；团队非正式估计若再给三个月激发改进，模型通过 ARA 或 CBRN 黄线概率约 30%、网络黄线约 5%，表明能力可能被低估；黄线阈值仍在迭代，可能随 RSP 更新而改变；报告未给出发布后长期使用中的实际风险数据。

[原文](https://www-cdn.anthropic.com/files/4zrzovbb/website/210523b8e11b09c704c5e185fd362fe9e648d457.pdf)
