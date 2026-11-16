# GAN训练不必每步最小化散度：通往均衡的多条路径

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/0bd58d03d4e8f56ead1ca9469ebdaed288f081f2aedfe940ca103ea36dc2cbb4.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2018-02-20

该报告（ICLR 2018，Google Brain与DeepMind）质疑将GAN训练视为逐步最小化散度的观点。作者首先澄清术语：区分minimax GAN（M-GAN）与非饱和GAN（NS-GAN），指出实践中默认实现是非饱和版本。在低维合成实验（平行线思想实验、1-D流形数据）中，非饱和GAN在Jensen-Shannon散度最小化理论预测会失败的设置下成功收敛到数据流形；对两个远离的Gaussian分布，非饱和损失也不会出现梯度消失。报告还把WGAN-GP式与DRAGAN式的梯度惩罚用于非饱和GAN（GAN-GP与DRAGAN-NS），在合成数据（以平方Fréchet距离评估，每设置1000次随机种子）以及Color MNIST、CelebA、CIFAR-10真实数据（Inception Score、MS-SSIM多样性、独立Wasserstein critic）上验证：两种梯度惩罚均提高稳定性、降低超参数敏感性、减少mode collapse。合成实验中每个生成器更新对应5次判别器更新，训练200000步；真实数据实验中除WGAN-GP外均用1次判别器更新，梯度惩罚系数λ=10。结论是GAN训练更宜理解为通过不必然逐步降低特定散度的轨迹逼近Nash均衡。

### 用途

可用于理解GAN训练动态与散度的关系，澄清“标准GAN”指minimax还是非饱和版本；也可为在非饱和GAN上应用梯度惩罚、评估超参数敏感性（四分位统计与最优结果）提供实验设计与结论依据。

### 证据与限制

合成实验基于已知真实参数的线性高斯流形和浅层判别器，结论不一定推广到复杂高维真实数据；真实数据实验依赖DCGAN/WGAN架构、Adam（β1=0.5, β2=0.9）与有限的超参数扫描（各27种设置），部分非饱和GAN结果引用自Rosca等（2017）早期论文；WGAN-GP在CIFAR-10上使用了与原论文不同架构，Inception Score不完全可比；报告中两种梯度惩罚之间没有明确优劣结论。

[原文](https://arxiv.org/pdf/1710.08446)
