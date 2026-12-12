---
article_id: 16cf1751e404a6fbc8ad
source_content_hash: 5c67292a1e06cbc1e1dfb8e284abf11adef8f49248532998903d272b8f25d52a
generated_at: '2026-12-11T03:19:33+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5c67292a1e06cbc1e1df
source_anchor: The base language models consistently demonstrate superior performance
  across a multitude of downstream tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:19:33+00:00'
  source_content_hash: 5c67292a1e06cbc1e1dfb8e284abf11adef8f49248532998903d272b8f25d52a
  reading_scope: full_text
---

# Qwen 技术报告：Qwen 系列大语言模型（1.8B/7B/14B）及 Code-Qwen、Math-Qwen

报告介绍阿里巴巴 Qwen 团队当时的 Qwen 系列大语言模型，包括 1.8B、7B、14B 三个规模的基础预训练模型，以及经 SFT 和 RLHF 对齐的 Qwen-Chat 聊天模型。预训练使用最多 3 万亿 token 的中英文等多语言文本和代码数据，采用基于 LLaMA 修改的 Transformer 架构（RoPE、RMSNorm、SwiGLU、untied embedding 等），词表约 152K；并通过 NTK-aware 插值、LogN-Scaling 和分层窗口注意力在推理时免费扩展上下文长度，使 Qwen-14B 在 16384 token 序列上困惑度降至 3.42。基准评测中 Qwen-14B 基础模型在 MMLU（66.3）、C-Eval（72.1）、GSM8K（61.3）、HumanEval（32.3）、BBH（53.4）等 7 项基准上超过此前的 13B 级开源最优模型，部分任务超过 LLaMA2-70B，但仍落后于 GPT-3.5 和 GPT-4。对齐方面，报告采用 ChatML 格式 SFT、约 6600 个标签分类体系构建偏好数据训练奖励模型并用 PPO 训练；在 300 条中文指令的人工评测中，RLHF 模型明显优于 SFT 模型，略逊于 GPT-4。工具使用方面，Qwen-Chat-14B 在内部 ReAct 工具调用基准上工具选择准确率 98、误调用率 2.4%，在内部 Code Interpreter 基准上代码可执行率 81.7%，在 Hugging Face Agent 基准 Run Mode 代码正确率 87.0%，接近 GPT-3.5。专项模型方面，Code-Qwen（7B/14B）在基础模型上继续用约 900 亿 token 的代码数据预训练并多阶段 SFT，Code-Qwen-14B-Chat 在 HumanEval 上 pass@1 达 66.4、HumanEvalPack 六语言平均 51.9；Math-Qwen-Chat（7B/14B）经数学 SFT 训练，Math-Qwen-14B-Chat 在 GSM8K 达 69.8、MATH 达 24.2，超过同规模开源模型，接近 Minerva-62B 和 GPT-3.5。

**阅读价值：**可用于了解 Qwen 初代系列（Qwen、Qwen-Chat、Code-Qwen、Math-Qwen）的模型架构选择、数据预处理与去重流程、SFT/RLHF 训练细节（如 PPO 超参数、KL 系数 0.04、奖励归一化策略）、上下文长度扩展技术组合及各模型在各基准上的当时成绩，也可作为对比同期开源模型（LLaMA2、Baichuan2、InternLM 等）的评测参考，其附录还包含 ChatML 数据格式示例、详细基准分数表和人工评测案例分析。

**证据与限制：**本报告反映的是 Qwen 团队当时发布并开源的 7B/14B 基础与聊天模型的情况，后续版本不在本报告范围内。基准分数多为官方报告或 OpenCompass 收集的最优结果，自动评测与 300 条中文指令的人工评测规模有限；工具使用、Code Interpreter 基准为团队自建且评测集排除了训练集中出现的插件；人类评测中 GPT-3.5/GPT-4 结果经由 OpenAI API（0613 版本）获取；Code-Qwen 与 Math-Qwen 评测以 pass@1 和准确率为准，报告自身承认这些评测不足以全面衡量模型与 GPT-4 的差距。

[原文](https://qianwen-res.oss-cn-beijing.aliyuncs.com/QWEN_TECHNICAL_REPORT.pdf)
