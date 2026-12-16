---
article_id: d5f3cd61361febf3e690
source_content_hash: 3c0312d708be2d899db3443e8d315897bc3f8f97f58362049caa6f95d331e478
generated_at: '2026-12-16T04:24:08+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3c0312d708be2d899db3
source_anchor: achieves 95 % of the performance with just 16 % of the parameters of
  task-finetuned models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:24:08+00:00'
  source_content_hash: 3c0312d708be2d899db3443e8d315897bc3f8f97f58362049caa6f95d331e478
  reading_scope: full_text
---

# OFASys 技术报告：面向多模态多任务通用模型的学习系统与 OFA+ 模型

该报告介绍阿里达摩院于2022年12月发布的多模态多任务学习系统 OFASys，其核心是用声明式“多模态指令”（multi-modal instruction）接口将任务表示与底层模型实现解耦，一条指令即可定义含多模态占位符（slot）的任务，系统自动生成训练与推理计划。系统提供 TEXT、IMAGE、VIDEO、AUDIO、BOX、STRUCT、MOTION 共 7 种模态预设和 23 个示例任务，支持 CLM、S2S、DDPM 等范式，包含逻辑/物理两层调度器以实现多任务训练。基于该系统训练的 OFA+ 模型首次将文本、图像、语音、视频和动作数据统一到单一模型：OFA+ (Generalist) 有 270M 参数，基于 17 个任务联合训练且不做任务微调；OFA+ (Generalist MoE) 采用按 slot 稀疏激活的 MoE 结构，共 455M 参数，在视频和音频任务上收敛更快。在 15 个可比任务上，OFA+ (Generalist MoE) 以 15 个任务微调专用模型 16% 的参数量达到其平均性能的 95%，在部分重叠任务上报告优于 Unified-IO（776M 参数）。

**阅读价值：**可用于了解多模态通用模型的系统化训练方法：声明式指令语法与 slot 机制便于快速定义跨模态任务；组件分层（预处理器、适配器、通用模型、损失与生成器）和梯度累积式多任务调度可作为构建多模态多任务框架的设计参考；OFA+ 各任务验证集结果可作为多模态联合训练效果的量化对照。

**证据与限制：**结果为作者自报的验证集评测（VQA v2 用 test-dev），部分任务缺少验证集未报告分数；专用模型与通用模型参数量不同，报告注明结果并非严格可比；与 Unified-IO 的对比基于不同任务混合和参数规模，非受控对照；文生动作任务因改用旋转参数学习而无法与已有基准直接比较；系统当时处于进行中的预印本阶段，U-Net 结构与多模态上下文学习等支持尚未完成。

[原文](https://arxiv.org/pdf/2212.04408)
