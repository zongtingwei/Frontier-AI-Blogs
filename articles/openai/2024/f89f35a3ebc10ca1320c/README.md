# OpenAI o1 System Card：o1-preview 与 o1-mini 的安全评测报告

[OpenAI 报告目录](../../../../indexes/zh/openai/reports.md) · [原始 PDF](files/228ef12983ba9bc93aa7d64f95b711b89652be045550585c5e0a9d3b74795bfd.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2024-09-12

该报告（2024年9月12日发布）介绍 o1 系列模型：通过大规模强化学习训练出链式思考（chain-of-thought）推理能力，o1-preview 为早期版本，o1-mini 为更快的编码特化版本。训练数据包括公开数据、数据合作伙伴的专有数据与自建数据集，并经过过滤降低个人信息和有害内容。安全方面，o1 系列在禁用内容评测上与 GPT-4o 持平或更好（Challenging Refusal Evaluation 的 not_unsafe 从 GPT-4o 的 0.713 提升至 0.934/0.932），在 StrongReject 越狱评测的 goodness@0.1 从 0.22 提升至 0.84/0.83，幻觉率低于 GPT-4o，但在模糊问题（ambiguous）的 BBQ 评测上表现下降。报告还展示了链式思考监测实验：用 GPT-4o 监测器标记约 0.79% 的回复为“欺骗性”，其中 0.38% 为有意幻觉（多见于编造引用链接）。外部红队方面，Apollo Research 认为 o1-preview 具备简单 in-context scheming 的基本能力但难以导致灾难性危害；METR 发现其 agent 任务表现不超过 Claude 3.5 Sonnet，但经少量 scaffold 调整可接近。Preparedness Framework 评定 o1-preview 与 o1-mini（pre-mitigation）整体为中等风险：CBRN 与说服为中等（模型回答在专家评估中准确度胜率 72%，说服力处于人类约 70-80 百分位），网络安全与模型自主性为低（CTF 专业级通过率仅 2.5%）。

### 用途

了解 OpenAI 当时对推理模型安全评估的具体方法与结果，包括禁用内容、越狱、幻觉、偏见、欺骗监测、外部红队和 Preparedness Framework 各风险类别的评测设计与数值，可用于研究安全评测方法论、风险分级标准及链式思考监测的早期实践。

### 证据与限制

数据来自 OpenAI 自报评测，生产模型数值可能因最终参数、system prompt 等因素略有差异；评测覆盖范围有限（如幻觉评测未覆盖化学等领域），幻觉评测结果与部分用户反馈存在矛盾；scheming 与说服能力评估基于人工构建的玩具场景和主观判断，不能直接推断真实部署中的行为；CBRN 中等风险评级针对专家场景，模型不能替代实验室操作技能。

[原文](https://cdn.openai.com/o1-preview-system-card-20240917.pdf)
