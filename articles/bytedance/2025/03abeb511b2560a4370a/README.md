# Seed1.6 技术介绍：多模态预训练、AdaCoT 自适应思考与高考泛化评测

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-25

博客介绍字节跳动 Seed 团队 2025 年发布的 Seed1.6 系列模型：基于 23B 激活/230B 总参数的 MoE 架构，经文本预训练、多模态混合持续训练和长上下文持续训练将序列长度扩展至 256K。后训练阶段推出 Seed1.6-Thinking（多阶段 RFT 与 RL）和 AdaCoT 自适应思考，按问题难度动态决定是否生成 CoT，Easy 任务触发率 37%（MMLU），难任务 90%–100%（AIME/BeyondAIME）。泛化评测中 Seed1.6-Thinking 在 2025 山东高考人文类得 683 分列首位、理科 648 分（换高清图后 676 分），在 JEE Advanced 数学五次采样全部满分。

### 用途

了解前沿大模型的预训练分阶段设计、AdaCoT 三种推理模式（FullCoT/NoCoT/AdaCoT）的实现思路，以及高考和 JEE 严规格评测的流程设计，可参考其缓解 overthinking 的奖励函数设计与图文混合输入对成绩的影响分析。

### 证据与限制

评测由 ByteDance Seed 团队自报，部分外部模型结果来自第三方技术报告或自行测试；Gaokao 材料为非官方来源，早期化学、生物题图像模糊导致低分，结论受输入质量影响；模型性能与得分对比不代表实际应用效果，未涉及湿实验或临床验证。

[原文](https://seed.bytedance.com/en/blog/introduction-to-techniques-used-in-seed1-6)
