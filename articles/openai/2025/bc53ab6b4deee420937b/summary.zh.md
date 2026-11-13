---
article_id: bc53ab6b4deee420937b
source_content_hash: e881f55807fdc430eab0d5786aa14eff1a2a96ad13710260a5488ea5b3830117
generated_at: '2026-11-13T07:22:18+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: dc6ea522bac052
source_anchor: The resulting dataset includes 30 fully reviewed tasks per occupation
validation: schema, Chinese text, exact source anchor, source version
---

# GDPval：衡量模型完成真实职业任务的表现

文章推出 GDPval，以美国九个行业的 44 类职业构建 1,320 项知识工作任务，并开放其中 220 项，交付物涵盖文档、幻灯片和表格等形式。评测由同行专家盲评模型与人工成果；官方报告 Claude Opus 4.1 在所测模型中表现最佳，近半任务达到或超过人工交付质量，GPT-5 在准确性方面突出。文章同时发布实验性自动评分服务，并探索模型规模、推理投入和任务上下文对成绩的影响。

**阅读价值：**为职业场景模型选型和成果验收提供比考试题更贴近交付物的评测参考，也可借鉴专家盲评与任务审核流程。

**证据与限制：**评测采用一次性交付，未覆盖需求澄清、多轮修改或完整岗位职责。文中约百倍速度和成本优势仅计模型推理与 API 费用，不含人工监督、迭代和集成；自动评分仍不如专家可靠。

[原文](https://openai.com/index/gdpval)
