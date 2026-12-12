---
article_id: cbf3bc00ed3069198ff6
source_content_hash: add9267bd838e6414febd8d27473990517d11dad9813ac9a74f201ef7ec65d0a
generated_at: '2026-12-11T03:18:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: add9267bd838e6414feb
source_anchor: achieves performance comparable to leading closed-source models, including
  Gemini-2.5 and GPT-
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:18:39+00:00'
  source_content_hash: add9267bd838e6414febd8d27473990517d11dad9813ac9a74f201ef7ec65d0a
  reading_scope: full_text
---

# Seed-X：7B参数多语言翻译大模型技术报告

报告介绍ByteDance Seed开源的Seed-X翻译模型家族（7B，基于Mistral-7B架构，词表扩展至65,269），包含instruct模型、RL模型和奖励模型。预训练分三阶段：通用阶段（以中英文为主的约6万亿单语token）、多语言主导阶段和纯平行语料阶段，覆盖28种语言；双语数据通过弱到强迭代方式构造与精炼。后训练阶段用236K实例做SFT（含职业语言学家标注的CoT数据），再用PPO强化学习，奖励来自人类偏好数据（约2万对）和无参考答案的DuPO双向回译奖励，刻意不用BLEU/BLEURT/COMET作奖励。在FLORES-200（756个翻译方向）和WMT-25上，Seed-X-PPO平均BLEURT为76.25、COMET为90.81，与Gemini-2.5-Pro、GPT-4o、Claude-3.5等超大闭源模型相当，显著超过Gemma3-27B、Qwen3-235B-A22B等更大开源模型；人工评测（0-4分）中Seed-X-PPO在14个方向平均3.73分居首，EN⇒XX表现最强。报告还分享训练经验：单语数据质量与多样性提升翻译能力，200B单语数据可将事实准确率从59.1%提升至67.7%；语言标签分隔符优于其他分隔符；指令微调中加入多平行数据反而损害性能。

**阅读价值：**为构建翻译专用LLM提供完整可复用的训练配方，包括三阶段预训练数据配比、CoT标注方案、PPO/DuPO奖励设计和消融实验结论；开源权重可直接用于28种语言间的翻译应用或作为翻译研究基线；其Seed-X-Challenge测试集可用于评测俚语、成语、网络用语等难例翻译。

**证据与限制：**模型刻意排除STEM、代码和推理数据，代码等通用能力有限；纯平行语料阶段导致部分核心语言能力和英文推理性能下降；评测中Tier 1超大模型在低资源语言方向仍保持明显优势；人工评测由项目方组织，覆盖中英到7种语言，不代表全部方向；报告发布于2025年8月，对标模型版本为当时版本。

[原文](https://arxiv.org/pdf/2507.13618)
