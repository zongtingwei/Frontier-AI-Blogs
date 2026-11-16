---
article_id: d5041e926ba1d4674e09
source_content_hash: c71330b1473889b992e74ca366c3ccba83607ccabbce557521b7e39337776030
generated_at: '2026-11-16T15:43:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c71330b1473889b992e7
source_anchor: a significant gap in performance (91.4% vs 43.6%), suggesting that
  there is significant room
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:51+00:00'
  source_content_hash: c71330b1473889b992e74ca366c3ccba83607ccabbce557521b7e39337776030
  reading_scope: full_text
---

# Perception Test：面向多模态视频模型的诊断基准技术报告

DeepMind 报告介绍 Perception Test 基准，用约100名参与者按37个脚本拍摄的11.6k真实视频（平均23秒），评估预训练多模态模型在 Memory、Abstraction、Physics、Semantics 四个技能区和描述性、解释性、预测性、反事实四类推理上的迁移能力。视频带六类密集标注：约190k物体轨迹、8.6k点轨迹、73.5k动作段、137k声音段、38k多选视频问答（mc-vQA）和约6k grounded 视频问答（g-vQA），数据按约20%/50%/30%划分为微调、验证和保留测试集（经评测服务器获取），并定义物体跟踪（平均IoU）、点跟踪（平均Jaccard）、时序动作/声音定位（mAP）、mc-vQA（top-1）和 g-vQA（HOTA）六个任务。基线结果方面，mc-vQA 上人类基线达91.4%，而 Flamingo-3B 零样本仅43.6%、8-shot 为45.8%，反事实问题上甚至低于随机；物体跟踪 SiamFC 在运动相机与动作物体上明显退化；MDETR+Stark 的 g-vQA 基线 HOTA 仅0.1。

**阅读价值：**可用于系统诊断多模态视频模型在记忆、直觉物理、抽象与语义理解上的短板；报告的分任务基线数值可作对比参照，微调/验证划分与评测代码已开源，适合模型评测与后续任务设计参考。

**证据与限制：**报告为2023年基线结果，仅涵盖当时的模型与有限脚本场景；Flamingo 基线未使用音频模态，部分基线为临时组合（如 MDETR+Stark）；人类基线基于126个问题的子样本，视频以桌面物体操作为主，不代表全部真实场景。

[原文](https://storage.googleapis.com/dm-perception-test/perception_test_report.pdf)
