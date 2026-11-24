# SGTM：通过梯度掩码将目标知识定位到指定参数以移除LLM能力

[Anthropic 报告目录](../../../../indexes/zh/anthropic/reports.md) · [原始 PDF](files/38ae0efe4ea46cf1dfe066ba401ff6b51aaeec1735f58bb78b0cf050b0dbfba4.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2025-12-05

报告提出 Selective GradienT Masking（SGTM），一种改进的 Gradient Routing 预训练时知识定位方法：在每个 transformer block 中指定少量注意力头和 MLP 隐藏单元为 forget 参数，对目标域样本屏蔽 θretain 的参数梯度使其只更新指定参数，对保留样本则在正向传播中将 forget 参数置零，训练结束后将 forget 参数清零以移除目标知识。在双语 TinyStories（64M 模型，去除西班牙语）实验中，报告量化了未标注 forget 数据向非 forget 参数的泄漏：8M 至 64M 参数范围内泄漏随规模增大而下降，64M 模型在最多 40% 未发现率下泄漏低于 0.02；梯度范数分析支持自增强定位机制。在英文 Wikipedia（254M 模型，3.7B token，去除生物学知识）实验中，SGTM 在任意固定 retain loss 下均比弱过滤和严格过滤取得更高的 forget loss，训练通用知识的计算效率损失约 5-6%。对抗性微调下 SGTM 需 350 步（92M forget token）才恢复基线损失，与严格过滤相当，而 RMU 仅需 50 步（13M token）。报告将方法定位为纵深防御中的一层，而非独立方案。

### 用途

为需要应对训练数据标签噪声的研究者提供了比数据过滤更稳健的预训练时能力移除方法参考：可用于在标注不完美场景下比较 retain/forget 权衡、设计知识定位机制，并了解对抗性微调下不同去学习方法（SGTM、RMU、数据过滤）的再学习速度差异；代码已在 GitHub 开源。

### 证据与限制

实验模型仅 64M 和 254M 参数，远小于前沿系统，结果只能视为概念验证而非大规模可扩展性证据；forget 集（约 4% 训练 token）占比可能高于真实场景；评测对象是移除西班牙语或 Wikipedia 生物学知识等代理任务，而非真实 CBRN 风险；评测以 loss 为代理指标，未在 WMDP 等直接探测危险能力的基准上验证；SGTM 对上下文攻击的脆弱性预计与数据过滤类似；通用知识上存在约 5-6% 计算效率损失。

[原文](https://arxiv.org/pdf/2512.05648)
