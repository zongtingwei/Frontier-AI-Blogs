---
article_id: 7b407445d69b4fc897ac
source_content_hash: a04469722953884c8a8971fcfea271fae2b25b756b3b07dfe95205bbffdfbe65
generated_at: '2026-11-16T07:17:44+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a04469722953884c8a89
source_anchor: while keeping the pretrained VLM architecture entirely untouched
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:17:44+00:00'
  source_content_hash: a04469722953884c8a8971fcfea271fae2b25b756b3b07dfe95205bbffdfbe65
  reading_scope: full_text
---

# Qwen-Drive-1.0：面向自动驾驶的视觉语言基础模型

博客介绍 Qwen-Drive-1.0，基于原生多模态 Qwen3.5-4B 构建，在不改动预训练 VLM 架构的前提下外接两个模块：BEV 感知头联合执行 3D 目标检测、语义占据预测和 BEV 地图分割；Planning Expert 通过 flow matching 生成 5 秒自车轨迹。训练基于 283 万条公开数据，统一轨迹格式后实现 10 Hz 稳定预测。SFT 版驾驶问答平均 69.43，在 WOD-E2E、NAVSIM 等开环、伪闭环与闭环评测中表现具有竞争力。

**阅读价值：**了解如何在保持通用 VLM 能力的同时通过外部模块扩展自动驾驶感知与规划能力；模型和训练方法已发布于 GitHub 与 Hugging Face，可用于驾驶场景适配研究。

**证据与限制：**博客自报基准结果，评测采用特定解码设置并以 Qwen-Plus 作为 LingoQA 评审；官方承认文本推理与生成轨迹之间的一致性仍有待加强，闭环 AlpaSim 得分低于 Alpamayo-1.5。

[原文](https://qwen.ai/blog?id=qwen-drive-1.0)
