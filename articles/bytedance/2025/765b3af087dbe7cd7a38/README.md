# UI-TARS技术报告：原生GUI自动交互Agent模型

[字节豆包 报告目录](../../../../indexes/zh/bytedance/reports.md) · [原始 PDF](files/999d01bdd86eb39df1c322d7ab2a48f9f10d8f8a6cb2af913591612712b3964e.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2025-01-21

该报告介绍UI-TARS，一个以纯截图为输入、模拟键鼠操作的端到端原生GUI agent模型，由ByteDance Seed与清华大学合作完成。模型在Qwen-2-VL（7B和72B）基础上用约50B token做三阶段训练（持续预训练、退火、DPO），核心创新包括：大规模GUI截图感知数据与元素描述/密集描述/状态转换描述/QA/SoM五类任务；跨平台统一动作空间与grounding训练；通过约600万条GUI教程和思维增强注入System-2推理（任务分解、里程碑识别、试错、反思等模式）；以及在数百台虚拟机上迭代收集、过滤在线轨迹，用反思微调和DPO利用错误样本。评测显示UI-TARS在10+个GUI agent基准上达到当时报告的最优结果：OSWorld 50步24.6分、15步22.7分，超过Claude Computer-Use的22.0与14.9；AndroidWorld 46.6分超过GPT-4o的34.5；ScreenSpot Pro 38.1分。消融表明System-2推理在域内单样本（Bo1）时反而不及System-1，但在多样本采样和域外（AndroidWorld）场景中优势明显。

### 用途

可用于了解纯视觉端到端GUI agent的技术路线，包括感知数据构建、统一动作空间设计、思维标注（ActRe与bootstrapping）、在线轨迹自举与反思调优/DPO的完整训练流程，以及GUI agent各阶段演化梳理和感知、grounding、离线/在线评测基准概览；报告开源了模型与代码，可据此复现或参考构建GUI自动化系统。

### 证据与限制

所有性能数据来自报告作者自报的基准评测，OSWorld为模拟环境且评分对3次运行取平均，与真实生产环境的可靠性可能不同；Claude、GPT-4o等对比基线的具体配置由作者设定；报告未给出大规模真实用户部署结果；DPO和反思调优依赖人工标注纠错，标注质量与成本的影响未充分量化。

[原文](https://arxiv.org/pdf/2501.12326)
