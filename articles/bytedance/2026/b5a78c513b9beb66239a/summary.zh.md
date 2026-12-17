---
article_id: b5a78c513b9beb66239a
source_content_hash: 6235632dcf8103cbff0c6491f940c7bab5267acf2b106d961f55b24b63f7c710
generated_at: '2026-12-16T12:53:57+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 6235632dcf8103cbff0c
source_anchor: The benchmark comprises 134 realistic and diverse tasks spanning six
  major capability domains
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:57+00:00'
  source_content_hash: 6235632dcf8103cbff0c6491f940c7bab5267acf2b106d961f55b24b63f7c710
  reading_scope: full_text
---

# EdgeBench：长时环境学习评测与经验缩放规律

EdgeBench 以134项、六类真实任务评测智能体从环境反馈中持续学习的能力，每项支持至少12小时运行，并开放51项任务和完整评测框架。约3.8万小时交互显示，跨任务平均表现符合 log-sigmoid 曲线，平均 R² 为0.998。另在18项初始表现相近任务上，对2025年9月至2026年5月模型做2小时评测，报告当时前沿模型学习速度约每三个月翻倍。

**阅读价值：**研究者可据此区分一次性解题与反馈吸收、策略调整能力，并利用开源任务和框架研究长时程、开放式环境中的学习曲线。

**证据与限制：**高拟合度是134项任务多次运行后的平均经验结果，不证明单个任务或所有环境服从同一规律；翻倍趋势受18项筛选任务、2小时窗口及所测模型代际限制，不能直接外推。

[原文](https://seed.bytedance.com/en/blog/edgebench-measuring-real-world-environment-learning-and-discovering-a-new-scaling-law)
