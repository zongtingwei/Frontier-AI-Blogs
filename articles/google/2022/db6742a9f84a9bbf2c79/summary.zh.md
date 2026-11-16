---
article_id: db6742a9f84a9bbf2c79
source_content_hash: 11faea4e2ff2f4f370ea81e86780d2f46b492989e2c185f3dca2bea8a84a4192
generated_at: '2026-11-16T15:44:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 11faea4e2ff2f4f370ea
source_anchor: MuZero-RC achieves an average 6.28% reduction in bitrate
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:39+00:00'
  source_content_hash: 11faea4e2ff2f4f370ea81e86780d2f46b492989e2c185f3dca2bea8a84a4192
  reading_scope: full_text
---

# 技术报告：用带自竞争奖励的 MuZero 优化 VP9 视频压缩码率控制

报告将 libvpx VP9 编码器两遍 VBR 模式下的码率控制（为每帧选择量化参数 QP）建模为约束马尔可夫决策过程（CMDP），目标是满足目标码率约束下最大化编码质量（PSNR）。针对拉格朗日松弛法在不同视频和码率下难以调参的问题，报告提出自竞争奖励机制：为每个[视频, 目标码率]对维护 PSNR 与超码量的指数移动平均作为历史基线，智能体先学会满足码率约束、再提升 PSNR，无需直接表示约束难度的参数。将该机制与 MuZero 结合得到 MuZero-RC 智能体，使用 Transformer-XL 与 ResNet-V2 子网络，训练 100 万步，actor 过程生成 4 亿帧；评测时直接取策略网络输出的最高概率 QP 而不运行 MCTS。在 YouTube UGC 数据集 3062 个 5 秒 480p 片段上，MuZero-RC 相比 libvpx 基线实现平均 4.72% 的 PSNR BD-rate 码率节省，加入 PSNR 减 0.005×超码量修正的 Augmented MuZero-RC 达到 6.28%；SSIM BD-rate 分别降低 3.68% 和 5.11%。约束满足方面，MuZero-RC 超码视频占比从 libvpx 的 64.00% 降至 20.34%，码率落在目标 ±5% 内的比例为 84.14%。附录显示基于拉格朗日松弛的对照智能体 PSNR BD-rate 反而劣化 256.37%。局限包括：自竞争要求每个[视频, 码率]对被编码多次，数据需求随视频数线性增长，对大规模数据集扩展性有限；实验仅覆盖 480p、[256, 768] kbps 码率范围。

**阅读价值：**了解如何将 MuZero 与自竞争奖励结合求解约束 RL 问题，用于视频编码码率控制；报告给出奖励公式（方程4）、网络架构细节、超参数与计算资源（TPU 与 3000 CPU 核），并提供拉格朗日法失败的对照实验，可指导类似的黑盒约束优化场景复现。

**证据与限制：**结果基于报告自建评测设置：3062 个 YouTube UGC 5 秒片段，仅限 480p 和 [256, 768] kbps 目标码率，基线为 libvpx 两遍 VBR（--cpu-used=1）；BD-rate 差异带 ±1 标准误（5 个随机种子）。报告指出方法在更大训练数据集上的扩展性受限，未来才可能用神经网络泛化历史基线；对其他编码格式、分辨率和编码器组件的推广属于报告中的展望，未经验证。

[原文](https://arxiv.org/pdf/2202.06626)
