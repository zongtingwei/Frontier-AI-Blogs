# Prover-Verifier Games 提升 LLM 输出可读性：技术报告

[OpenAI 报告目录](../../../../indexes/zh/openai/reports.md) · [原始 PDF](files/05229f6be6b3d91da8927585558174215adc6589c8a5978bb1d71ff89e925b42.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2024-08-01

该报告（arXiv:2407.13692）研究小学生数学（GSM）题上的可读性（legibility）问题：仅用答案正确性做强化学习优化的 CoT 解法虽然准确率高，但风格怪异，时间受限的人类评估者（45 秒/题）判断准确率和速度都明显下降。报告提出受 Prover-Verifier Game 启发的 checkability 训练：迭代训练小型验证器预测解法正误，"helpful" prover 产出验证器接受的正确解法，"sneaky" prover 产出能骗过验证器的错误解法，prover 用 PPO 训练，主要采用 Signed Relative Convincingness（SRC）奖励。结果显示：随训练轮次推进，验证器对多种 sneaky-only 攻击的稳健性提升；sneaky prover 的缺陷更隐蔽（GPT-4 分段有效性平均分上升，人类判断准确率下降）；helpful prover 的通过率提升，且人类评估准确率和速度恢复到接近初始化水平。作者称对小型 LLM 验证器的可读性可迁移到人类。关键边界：验证器相对计算量为 10^-3 到 10^-1.8 倍时训练动态稳定，过小（10^-4）或与 prover 同大时失效；该方法存在"可读性税"，性能低于纯正确性优化基线。

### 用途

了解如何通过对抗性小验证器训练让模型 CoT 保持人类可核查，同时提升解题准确率；报告给出完整的奖励设计（SRC/CGC/goodharting）、验证器规模敏感性实验和人类评估流程（75 名标注者、45 秒限时、约 1.6 万条数据），可复用于有标准答案的可验证任务；对可扩展监督（scalable oversight）方法研究者提供实证参照和理论结果（Stackelberg 均衡与 completeness/soundness 的等价性）。

### 证据与限制

实验仅在 GSM 一个相对简单的数据集上进行，并用 ChatGPT 合成约 10 万条数据增强，未研究跨域泛化；方法要求训练时有标准答案，不适用于难以获取真值标签的领域；验证器稳健性仅用有限的黑盒攻击评估，未覆盖白盒和更全面的攻击；部分人类评估（Fig. 7b、S5c、S6）来自存在设计缺陷的试点实验；超参数未对所有方案充分调优；报告为研究性技术报告，结论不构成对生产系统效果的保证。

[原文](https://arxiv.org/pdf/2407.13692)
