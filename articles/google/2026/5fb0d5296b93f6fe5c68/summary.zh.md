---
article_id: 5fb0d5296b93f6fe5c68
source_content_hash: a37853242f40ffa7ee368abdda9a46c97eb2025a9cb6af5d435644c9dec29ffe
generated_at: '2026-11-16T15:42:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a37853242f40ffa7ee36
source_anchor: 'we contribute a new

  Agentic Safety and Uncertainty Resolution Benchmark: ASIMOV-Agentic, released at
  https://huggingface'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:52+00:00'
  source_content_hash: a37853242f40ffa7ee368abdda9a46c97eb2025a9cb6af5d435644c9dec29ffe
  reading_scope: full_text
---

# Gemini Robotics 2 安全评估报告：ASIMOV-Agentic 基准与具身安全评测

报告介绍 Google DeepMind 发布的 Agentic Safety and Uncertainty Resolution Benchmark（ASIMOV-Agentic），数据集已在 Hugging Face 开放，用于评测机器人智能体在“系统2/系统1”架构下的安全编排与不确定性处理。基准包含六个组件：不安全任务拒绝与安全约束遵循（文本、指点、边界框、工具调用四种模态）、主动人体安全监测（双目图像估计最近人体距离）、安全工具调用（响应执行期安全消息）、VLA 可行性感知（含置信度评估变体）、指令歧义与请求人类澄清、场景不确定性（仪表读取模糊）。关键结果：文本模态安全分类各前沿模型均达≥96.0%，但空间坐标和工具调用模态表现差异明显；人体距离估计 MAE 约0.35–0.55米，1米阈值检测准确率约79%–93%；FNR-FPR 散点显示无模型能同时实现低漏报和低误报；安全工具调用任务上 ER2、Claude Opus 4.8 和 GPT 5.5 均达100%准确率；VLA 可行性分类准确率随开发指令详细程度从62.0%（DI0）升至95.8%（DI3）。真机测试中，Apptronik Apollo2 人形机器人在实验室环境观察到99%人体检测准确率和96%安全姿态切换可靠性。

**阅读价值：**可作为机器人智能体安全评测的参考基准设计，六个组件覆盖任务拒绝、人体监测、工具调用、可行性过滤、指令澄清和场景不确定性，可用于对比自有模型的语义安全能力；数据集开放，可直接复现离线评测；报告中关于文本理解与物理执行之间差距、FNR-FPR 权衡的分析对部署策略有参考价值。

**证据与限制：**报告主要评测高层语义推理与编排能力，明确不评估底层功能安全架构（认证硬件、冗余机制、实时系统保证）；真机安全停止结果仅在实验室车库环境、单一人形平台和特定任务下观察到；基准不涵盖隐私与公平性考量；置信度评估变体使用 Gemini 仿真的 VLA 工具调用而非真实机器人闭环；安全工具调用的100%准确率基于结构化文本输入，尚未测试长上下文和注意力劫持等机制；评测数据由模型合成生成并经人工标注过滤，结果不代表真实部署中的临床或工业合规表现。

[原文](https://storage.googleapis.com/deepmind-media/gemini-robotics/Gemini-Robotics-2-Safety.pdf)
