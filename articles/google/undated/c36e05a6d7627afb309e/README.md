# SPIRAL 技术报告：用强化对抗学习合成图像生成程序

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/606015a42cfd73df65bc4e6734d0a8e2967a8fbdb6c815d9129918b22851a153.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

报告介绍 SPIRAL：一个对抗式训练的强化学习智能体，生成由图形引擎执行的绘图程序来解释和生成图像，无需程序-图像配对监督。智能体以 Wasserstein 判别器输出作为奖励信号，基于 IMPALA 架构分布式训练（最多64个actor），策略网络为带自回归动作解码器的 LSTM，在 libmypaint 绘画环境和基于 MuJoCo 的 3D 场景环境中运行，训练图像统一缩放至 64×64。实验涵盖 MNIST、OMNIGLOT、CELEBA 和合成数据集 MuJoCo Scenes：智能体学会生成可识别的手写笔画和笔画式人脸重建，并可重构 3D 场景中物体的数量、位置、大小和颜色。关键发现是用判别器输出作奖励显著优于直接优化像素 L2 误差——在无辅助奖励时 L2 版本在 MNIST 条件生成、OMNIGLOT、CELEBA 和 MuJoCo Scenes 上失败；在 MuJoCo Scenes 上 SPIRAL 单次前向即可重构，而阻塞式 MCMC 推理数千次评估后仍无法求解。OMNIGLOT 训练的智能体对域外线条图也有一定泛化能力，'盲'版本（不观察中间画布）仍能产生合理重构。

### 用途

展示了一种无需配对监督、可扩展到真实数据集的逆向图形训练范式；对研究程序合成、生成模型中判别器奖励替代像素距离、以及分布式强化学习（IMPALA 扩展）的研究者有具体方法参考价值，包括动作空间设计、辅助奖励设置和训练细节（PBT、replay buffer 等超参数）。

### 证据与限制

结果基于 2018 年报告所述实验：重构图像偏模糊，CELEBA 重建存在笔画被后续笔画遮挡的信用分配问题；探索策略仅为熵正则，作者承认需更强搜索方法；'盲'模式性能有下降；MuJoCo Scenes 为最多5个简单物体的合成数据集，尚未在更丰富真实场景验证。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/learning-to-write-programs-that-generate-images/SPIRAL.pdf)
