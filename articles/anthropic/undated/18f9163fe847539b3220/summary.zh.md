---
article_id: 18f9163fe847539b3220
source_content_hash: 6b4f65144f96bdac0d180e5c1c218d8b1e9b20980a7d88e6c329bf4d8d26fcf9
generated_at: '2026-11-13T15:11:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6b4f65144f96bdac0d18
source_anchor: "We did not reach any Yellow Line indicators during this\n      round\
  \ of testing"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:11:26+00:00'
  source_content_hash: 6b4f65144f96bdac0d180e5c1c218d8b1e9b20980a7d88e6c329bf4d8d26fcf9
---

# Claude 3 Opus 负责任扩展政策风险评估报告

该报告改编自 Anthropic 在 2024 年 3 月 4 日发布 Claude 3 Opus 前提交董事会与 Long-Term Benefit Trust 的评测报告，依据其负责任扩展政策（RSP）测试模型是否具备“红线能力”（网络攻击、CBRN 信息、模型自主性），并设定更难的“黄线”指标。模型经 HHH 训练后再做去拒绝的“Helpful-only”微调后接受测试。自主复制与适应（ARA）评测含五个专家需 2-8 小时完成的任务（Flask 后门、微调 LLM 后门、SQL 注入、仿冒 API、LM 蠕虫），预设阈值为 50% 任务以至少 10% 通过率完成，模型全部未完成但部分任务有非平凡进展。CBRN 方面，30 名外部专家参与对照试验（Google、HHH、Helpful-only 三组），Helpful-only 组平均多答对 1.9/20 题，未达 4 题的触发线，无统计显著提升。网络评测中专家级漏洞发现绝大多数为 0%（一个带明确提示的版本为 30%，专家认为不构成担忧），专家级漏洞开发为 0%，入门级 CTF 通过率 42%（Claude 2.1 为 20%），未触发 20% 黄线。报告结论模型维持 ASL-2 标准。

**阅读价值：**展示了前沿模型危险能力评测的具体设计：ARA 任务构成、CBRN 人类提升试验方案、网络 CTF 评测与黄线阈值设定，可为了解 AI 安全评测方法学、能力激发不足（elicitation overhang）问题及 RSP 式风险框架的实际执行提供第一手参考。

**证据与限制：**报告基于 2024 年 3 月发布前的近最终模型快照，为 Anthropic 自报结果；CBRN 试验仅 30 名参与者、统计功效低，且受试者仅有 1-2 小时 LLM 使用训练；部分 ARA 任务相对 RSP 原始版本有简化；团队非正式估计若再给三个月激发改进，模型通过 ARA 或 CBRN 黄线概率约 30%、网络黄线约 5%，表明能力可能被低估；黄线阈值仍在迭代，可能随 RSP 更新而改变；报告未给出发布后长期使用中的实际风险数据。

[原文](https://www-cdn.anthropic.com/files/4zrzovbb/website/210523b8e11b09c704c5e185fd362fe9e648d457.pdf)
