---
article_id: edebd9bf64b1999fe8a9
source_content_hash: 7e0f13e248f5d786e5df975e56dc6a2ffe4b8a1250eaeb9611f7f8092780912b
generated_at: '2026-11-13T07:50:17+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1442c1ffb9df3f
source_anchor: In VALOR, the policy encodes contexts from a noise distribution into
  trajectories
validation: schema, Chinese text, exact source anchor, source version
---

# 基于变分推断的选项发现算法

摘要提出 VALOR，将变分选项发现与变分自编码器联系起来：策略把噪声分布中的上下文编码为轨迹，解码器再从完整轨迹恢复上下文。研究还提出按解码器表现逐步增加上下文数量的课程学习方法，报告其能稳定 VALOR 及既有方法的训练，使单个智能体比固定上下文分布下学到更多行为模式，并考察方法局限与下游用途。

**阅读价值：**为无监督发现多样化行为提供研究参考，尤其适合思考如何通过轨迹可辨识性和自适应课程控制技能学习难度。

**证据与限制：**输入仅为摘要，未提供实验环境、行为模式数量或下游成绩；文中提及考察下游适用性，不等于已证明所学选项普遍改善下游任务。

[原文](https://openai.com/index/variational-option-discovery-algorithms)
