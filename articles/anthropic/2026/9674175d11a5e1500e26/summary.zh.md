---
article_id: 9674175d11a5e1500e26
source_content_hash: 3577e2a8f837b8efd7459b70da19f2e6742e632c95f0830a50dd0406f12f44a4
generated_at: '2026-12-13T12:35:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3577e2a8f837b8efd745
source_anchor: a three-agent architecture—planner, generator, and evaluator—that produced
  rich full-stack applications over multi-hour autonomous coding sessions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:52+00:00'
  source_content_hash: 3577e2a8f837b8efd7459b70da19f2e6742e632c95f0830a50dd0406f12f44a4
  reading_scope: full_text
---

# Anthropic 介绍面向长时间自主应用开发的多智能体 harness 设计

博客介绍 Anthropic 作者借鉴 GAN 思路构建生成器-评估器多智能体架构：先用四个评分标准（设计质量、原创性、工艺、功能性）把主观设计判断变为可评分项，再用规划器、生成器、评估器三智能体系统（通过 Playwright 实测应用、按 sprint 合同验收）做长时间自主编码。前端设计实验中迭代评分逐步上升，全栈实验用 Opus 4.5 时 harness 输出明显优于单智能体（如游戏核心功能可用），换 Opus 4.6 后移除 sprint 结构仍能连贯运行两小时以上，评估器仍能查出音频录制桩实现等功能缺口。

**阅读价值：**可借鉴的具体做法包括：把主观质量拆成可评分标准并用少样本校准评估器、用独立且被调成怀疑态度的评估器解决自我评价偏宽松问题、用文件通信和 sprint 合同衔接规划与实现，以及模型升级后逐个移除组件以检验 harness 中哪些部分仍在起作用。

**证据与限制：**结论基于作者自述的少量案例实验（复古游戏生成器、浏览器 DAW 等），成本高（一次约 4 小时、124 美元 token 费用）；输出仍有布局小问题、未发现的深层 bug、AI 集成体验粗糙等缺陷；评估器对音乐品味等无法验证的维度作用有限，效果对比为作者主观评估而非系统性基准测试。

[原文](https://www.anthropic.com/research/harness-design-long-running-apps)
