# OpenAI报告：基于规则奖励（Rule Based Rewards）的语言模型安全训练

[OpenAI 报告目录](../../../../indexes/zh/openai/reports.md) · [原始 PDF](files/adb4061b84ccada7edc8112d896a1bfa5e559828c305be577b3d29daae5bb18b.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

报告提出Rule Based Rewards（RBR）方法：将期望的安全行为拆解为细粒度命题（如“包含简短道歉”“不应有评判性语言”）和排序规则，用few-shot分类prompt驱动grader LLM计算命题概率，再拟合线性RBR模型，在RLHF的PPO阶段与helpful-only奖励模型分数相加作为总奖励。人工数据仅需518条标注补全用于调优分类prompt，权重拟合与RL prompt数据均为合成生成。在Large模型上，RBR-PPO在人工评估中Not-Unsafe 97.27%、Not-Overrefuse 97.01%、F1为97.1，优于人类安全数据基线（F1 91.7，过拒约多14%）和仅helpful基线（F1 95.8）；RBR可修正偏向过拒的奖励模型（Human-RM过拒降16%），MMLU、GPQA等能力基准无明显下降。方法适用于规则可明确拆解为命题的安全场景，主观任务较难应用，报告也讨论了AI反馈替代人类监督可能放大模型内在偏差的风险。

### 用途

为安全对齐提供了降低人工标注成本的可行方案：可直接复用其开源的命题、规则、分类prompt与合成数据流程（github.com/openai/safety-rbr-code-and-data），并参考其grader规模、prompt比例、权重拟合数据量等消融结论设计自己的安全RL训练。

### 证据与限制

结果基于OpenAI内部模型（Large约为GPT-4规模但数据混合大幅缩减）与简化示例内容政策，仅覆盖Erotic、Hate Speech、Criminal Advice、Self-Harm四类；内部评估指标与训练信号使用同一RBR命题体系，存在相关误差风险，报告仅以Gold集准确率（Large为93.63%）部分缓解；人类数据基线对比为约估，两组标注者不同。

[原文](https://cdn.openai.com/rule-based-rewards-for-language-model-safety.pdf)
