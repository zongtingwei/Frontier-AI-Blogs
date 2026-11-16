---
article_id: de1a91fe6feaf6e01df0
source_content_hash: bc93266b81d1af61a18f8455f8fb9d43110e2d9bdb029f9e03caca2394cd2a27
generated_at: '2026-11-16T13:02:52+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: bc93266b81d1af61a18f
source_anchor: OFASys, an AI framework targeting multimodal multitask learning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:51+00:00'
  source_content_hash: bc93266b81d1af61a18f8455f8fb9d43110e2d9bdb029f9e03caca2394cd2a27
  reading_scope: full_text
---

# OFASys：用一行指令实现多模态多任务学习

OFASys以Instruction模板描述任务输入和输出，自动解析为任务计划，并通过模态预处理器、适配器、统一计算模型及调度器组织多模态训练和推理。基于该框架训练的OFA+覆盖文本、图像、语音、视频和运动数据，在23个任务、7种模态上保持专用模型95%以上的性能。

**阅读价值：**可用于快速搭建多模态多任务实验，减少数据预处理、模型组装、批处理和设备调度的工程工作。

**证据与限制：**95%以上性能是博客对OFA+与专用模型的总体报告，未给出所有任务的单项细节；效果依赖任务计划、数据和训练配置。

[原文](https://qwenlm.github.io/blog/ofasys)
