# REBAR：离散潜变量模型的低方差无偏梯度估计报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/a81f6e724d73460b2714787761370ee713f365062014aea99499ec0e0f738961.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2017-11-06

报告提出REBAR梯度估计器，用于含离散潜变量模型的训练。REINFORCE类估计无偏但方差高，Gumbel-Softmax/Concrete连续松弛方差低但有偏；REBAR构造基于松弛模型REINFORCE估计与重参数化梯度之差的控制变量，并对控制变量做条件边缘化（利用z|b的可重参数化性），得到低方差且无偏的估计。报告还修改Concrete松弛使高温极限下与MuProp关联（SimpleMuProp），并因估计对所有温度λ无偏，可在线优化λ以进一步降方差，免去调节该超参数。实验在玩具问题上显示有偏的Concrete估计收敛到次优随机解，而无偏估计收敛到最优；在静态二值化MNIST和Omniglot上训练sigmoid belief network、在MNIST上做上半像素预测下半像素的结构化预测任务，REBAR在多数配置下梯度方差最低（对数尺度），训练变分下界通常更快收敛且终值更好，如MNIST两层线性生成模型训练下界-98.8（NVIL为-99.6，Concrete(0.1)为-99.62）。多层的朴素REBAR需每层一次网络前向传递。

### 用途

为含离散潜变量（Bernoulli或类别变量）的变分推断和生成模型训练提供同时满足无偏与低方差的梯度估计方案，可用于实现REBAR、对比NVIL/MuProp/Concrete等估计器，或参考其在线调温、条件边缘化和共同随机数耦合等方差缩减技巧；附源代码位置。

### 证据与限制

实验限于二值/类别潜变量的SBN、MNIST与Omniglot基准及一个玩具问题，多层朴素实现需n次网络前向传递，计算量为NVIL约两倍；训练下界改善不直接等同于测试对数似然改善，作者观察到测试集上的过拟合且换推断网络未能完全解决；RL应用与Q函数扩展仅为建议，未实验验证。

[原文](https://arxiv.org/pdf/1703.07370)
