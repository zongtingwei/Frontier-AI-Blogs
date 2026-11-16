---
article_id: d0b367511c91a878ccaa
source_content_hash: e6fe7800f8f1e24a35023443b774ec94b3e0aba80806112288f5f0088146f44b
generated_at: '2026-11-16T15:47:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e6fe7800f8f1e24a3502
source_anchor: use selective parameter activation technology to reduce resource
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:25+00:00'
  source_content_hash: e6fe7800f8f1e24a35023443b774ec94b3e0aba80806112288f5f0088146f44b
  reading_scope: full_text
---

# Gemma 3n 模型卡：面向低资源设备的多模态开源模型技术报告

报告介绍 Google DeepMind 的 Gemma 3n 系列模型，针对低资源设备高效运行设计，支持文本、图像、视频和音频输入并生成文本输出，提供预训练与指令调优两种开放权重变体。模型采用选择性参数激活技术，有效运行规模为 2B 和 4B 参数（E2B/E4B），低于实际总参数量；训练数据约 11 万亿 token，覆盖 140 多种语言，知识截止日期为 2024 年 6 月。输入支持 32K token 上下文，图像归一化为 256x256 至 768x768 分辨率并编码为 256 token，音频以每秒 6.25 token 编码。训练使用 TPU 硬件（TPUv4p、TPUv5p、TPUv5e）及 JAX 和 ML Pathways 软件。基准评测以 float32 全精度进行，预训练模型 E4B 在 HellaSwag 10-shot 达 78.6、BIG-Bench Hard 达 52.9，指令调优模型 E4B 在 MMLU 0-shot 达 64.9、HumanEval pass@1 达 75.0、MGSM 0-shot 达 60.7、LiveCodeBench v5 pass@1 达 25.7、AIME 2025 达 11.6。安全评估覆盖儿童安全、内容安全和代表性伤害三类，结果显示高严重度违规较此前 Gemma 模型显著减少。

**阅读价值：**帮助开发者在选择端侧多模态开源模型时了解 Gemma 3n 的有效参数规模、输入输出规格、训练数据构成和各基准具体分数，便于对比 E2B 与 E4B 在推理、多语言、代码与 STEM 任务上的能力差异，并据此判断是否适合低资源设备部署或后续微调。

**证据与限制：**报告为模型卡，基准分数为官方自报评测结果，以 float32 全精度测得，实际部署表现可能因量化或推理框架不同而变化。安全评估测试主要使用英文提示，且未启用安全过滤器以评估模型本身能力。模型可能生成错误或过时的事实陈述，对开放式复杂任务、语言细微差别和常识推理存在局限；ECLeKTic 分数（E4B IT 仅 1.9）显示部分跨语言知识任务表现很弱。

[原文](https://ai.google.dev/gemma/docs/gemma-3n/model_card)
