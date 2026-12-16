# VideoWorld：从无标注视频学习知识的自回归视频生成模型技术报告

[字节豆包 报告目录](../../../../indexes/zh/bytedance/reports.md) · [原始 PDF](files/74aadabe364d6b57eb3eb8b589d13465d8bf25ccebf9589977f85d5bda3b5604.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2025-03-05

报告提出VideoWorld，仅用无标注视频以下一token预测范式训练自回归视频生成模型，在视频围棋（Video-GoBench）和机器人操作（CALVIN、RLBench）上测试知识获取能力。基础框架由VQ-VAE（MAGVIT-v2、FSQ量化）和Llama架构transformer组成，报告给出两个关键发现：仅视频训练即可学到规则、推理与规划能力；视觉变化的紧凑表示对知识学习至关重要。为此提出Latent Dynamics Model（LDM），将未来H步视觉变化压缩为latent codes并与帧预测联合训练。在Video-GoBench上，300M参数的VideoWorld达到5段水平（Elo 2317 vs KataGo-5d 2253），不依赖搜索或奖励机制；在CALVIN ABCD→D划分上，仅视频训练即接近使用动作标签的oracle模型（如Push 56.2% vs 75.4%），加入30k条轨迹后Push达72.7%。消融涵盖压缩长度、codebook大小、数据来源与质量，并用UMAP可视化和latent code干预分析模型的前向规划。

### 用途

可用于了解仅凭视觉信号训练生成模型获取规则与规划能力的可行路径、LDM紧凑表示设计思路及其消融结论，报告开源了代码、数据和Video-GoBench基准，适合视频世界模型与无监督决策学习方向的研究者复现和对照实验设置。

### 证据与限制

实验限于简化视觉的围棋环境和仿真机器人任务（CALVIN、RLBench），报告自认在真实世界场景仍面临高质量视频生成与泛化挑战；机器人评测基于500个随机采样任务的仿真成功率，IDM仍需少量动作标签数据训练；各结果对应报告当时的模型与数据设置。

[原文](https://arxiv.org/pdf/2501.09781)
