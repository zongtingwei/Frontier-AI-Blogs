---
article_id: 646f1157fd8be029a59f
source_content_hash: 9871eb55370328bc8422d9c505d5f22ff367a7911887347c3aeb25e5201f1fff
generated_at: '2026-12-19T06:32:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9871eb55370328bc8422
source_anchor: trained to think for longer before responding. These are the smartest
  models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:32:36+00:00'
  source_content_hash: 9871eb55370328bc8422d9c505d5f22ff367a7911887347c3aeb25e5201f1fff
  reading_scope: full_text
---

# OpenAI o3 与 o4-mini 发布：具备完整工具调用的推理模型

博客介绍 OpenAI 于 2025 年 4 月发布的 o3 和 o4-mini 推理模型。o3 主打编码、数学、科学与视觉感知，在 Codeforces、SWE-bench、MMMU 等基准上当时达到 SOTA，外部专家评测中在困难现实任务上重大错误比 o1 少 20%；o4-mini 为小型高效模型，在 AIME 2024 与 2025 数学竞赛上表现最佳，使用 Python 解释器时在 AIME 2025 达到 99.5% pass@1（o3 为 98.4%）。两模型首次可在 ChatGPT 中以代理方式组合使用网页搜索、Python 文件分析、图像推理和图像生成等全部工具，并可将图像直接纳入思维链（如解读模糊白板照片或手绘草图）。官方报告称两模型在内部拒绝基准上表现良好，按更新版 Preparedness Framework 评估在生物化学、网络安全与 AI 自我提升三方面均低于"High"阈值；伴随发布的 Codex CLI 是开源的终端编码代理。

**阅读价值：**了解两款模型当时的基准成绩、成本性能对比、多模态"用图像思考"机制与安全评估方法，可用于查阅 SWE-bench 与 AIME 评测细节、API 访问方式，或评估 Codex CLI 等终端编码代理的历史设计思路。

**证据与限制：**所列可用性与能力均反映 2025 年 4 月发布时情况：o3 与 o4-mini 已从 ChatGPT 下架并在 API 中弃用。AIME 成绩是在提供 Python 解释器等工具的条件下取得，官方明确不可与无工具模型比较；SWE-bench 使用固定的 n=477 任务子集，浏览评测因 ChatGPT 与 API 搜索后端差异可能不完全可复现；错误率下降与成本结论为厂商自报，评测细节见官方 system card。

[原文](https://openai.com/index/introducing-o3-and-o4-mini)
