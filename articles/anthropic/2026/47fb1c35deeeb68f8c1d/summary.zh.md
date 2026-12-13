---
article_id: 47fb1c35deeeb68f8c1d
source_content_hash: e1929e1767d2fc621a222d407300ab48ebfc48f3cbf143efae61a6ca64083f8b
generated_at: '2026-12-13T12:34:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e1929e1767d2fc621a22
source_anchor: we developed a new series of demonstrations and evaluations that assess
  AI models’ ability
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:50+00:00'
  source_content_hash: e1929e1767d2fc621a222d407300ab48ebfc48f3cbf143efae61a6ca64083f8b
  reading_scope: full_text
---

# Project Pilot：AI 模型自主控制无人机执行定位与跟踪任务的评测

Anthropic 与 Andon Labs 开展 Project Pilot，测试 AI 模型控制四旋翼无人机在室内办公环境中定位并跟踪指定人员，并发布 Drone-Bench 基准。该基准将任务分解为重建、定位、导航、检测、跟踪五个子任务，并用人类-AI 团队编写的算法作为基线，评测了来自三家开发商的 15 个模型。结果显示新模型在各子任务上逐步进步，表现最好的 Claude Fable 5 在除重建外的所有任务上超过基线，真机端到端测试中检测和跟踪优于基线，但因重建误差累积而无法自主跨房间导航；其平均成绩达到基线的仅五个任务中的三个。

**阅读价值：**了解将无人机监控任务分解为可复现评测的方法，以及当前前沿模型在硬件控制各环节的具体表现与短板；对评估 AI 控制机器人能力的基准设计和可靠性度量（平均成绩与单次最好成绩的差距）有参考价值。

**证据与限制：**实验局限明显：无人机飞行速度慢，仅在单一办公室平面和少量人员中测试，未在户外或大人群中测试；基线并非人类能力下限或人机协作上限。Andon Labs 负责运行评测，Anthropic 未接触 Drone-Bench；结果反映的是评测时的模型能力，不能直接推断真实运营场景下的表现。

[原文](https://www.anthropic.com/research/project-pilot)
