---
article_id: f53ccaadc6eb26e56116
source_content_hash: ae06c77876b232bfed9cb15cf7b9568b50fe58cea0178a4ee27887677bc29616
generated_at: '2026-11-16T13:13:28+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ae06c77876b232bfed9c
source_anchor: Our second-generation Tensor Processing Units (TPUs) are coming to
  Google Cloud
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:28+00:00'
  source_content_hash: ae06c77876b232bfed9cb15cf7b9568b50fe58cea0178a4ee27887677bc29616
  reading_scope: full_text
---

# Google Cloud 第二代 TPU：训练与推理机器学习模型

博客宣布第二代 Tensor Processing Units 进入 Google Cloud，可同时用于机器学习训练和推理，最初通过 Google Compute Engine 提供。单个 TPU 设备最高可达 180 teraflops，64 个 TPU 组成的 TPU pod 最高提供 11.5 petaflops；Google 还报告某大型翻译模型从使用 32 个 GPU 训练一天，缩短为使用八分之一 TPU pod 在一个下午达到相同准确率。Cloud TPU 支持 TensorFlow、CPU/GPU 混用，并计划通过 TensorFlow Research Cloud 向研究人员免费提供 1,000 个 Cloud TPU。

**阅读价值：**可用于评估当时云端专用加速器的训练、推理、批处理和生产部署思路，并参考 TPU pod、TensorFlow 接口和研究计算资源的设计。

**证据与限制：**性能和训练时间均为 Google 官方报告，未说明完整实验配置、成本、模型规模或独立复现结果；Cloud TPU、Alpha 计划和研究云的可用性属于当时公告，不能据此推断当前服务状态。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-cloud-offer-tpus-machine-learning)
