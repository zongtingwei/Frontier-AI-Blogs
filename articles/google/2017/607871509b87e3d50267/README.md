# Sharp Minima Can Generalize For Deep Nets：锐极小值也能泛化的理论分析报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/997b6a7863cf10bb834b25d23984e2f614d4039d004240fd24f8683646b1e7da.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2017-05-15

这份ICML 2017技术报告（arXiv:1703.04933，作者Laurent Dinh、Razvan Pascanu、Samy Bengio、Yoshua Bengio）质疑“平坦极小值带来更好泛化”这一流行假设。作者利用ReLU网络的非负齐次性产生的不可辨识性（α-scale变换 (θ1,θ2)→(αθ1,α⁻¹θ2) 不改变模型行为），构造性证明：对单隐层修正网络，任意极小值的体积ε-flatness可无限大（Theorem 2）；通过等价重参数化可将Hessian谱范数或任意多个特征值任意放大或缩小（Theorems 3-5）；每个极小值都观测等价于任意锐或任意平的极小值；Keskar等人的ε-sharpness同样可被操纵。进一步，若允许重参数化（如weight normalization），损失面几何可任意改变而不影响泛化；输入表示的选取也影响基于梯度的泛化度量（附录C还证明该类损失函数不满足Lipschitz连续）。结论是：脱离具体参数化和输入表示，平坦性不能作为泛化的解释。

### 用途

适用于理解为什么“平坦/锐利极小值”类泛化指标在深度网络中不可靠，帮助研究者在设计或解读基于Hessian、sharpness的实验时避免几何伪影；报告给出各定义（体积ε-flatness、Hessian谱范数与trace、ε-sharpness）被操纵的构造性证明，可作为评估泛化度量合理性的理论参考。

### 证据与限制

结论主要是针对含ReLU（及leaky ReLU、maxout、深线性网络等非负齐次模型）的结构性理论论证与构造性反例，未包含新的大规模实验验证；作者也未能否定随机子空间ε-sharpness与Chaudhari等人的宽谷概念（报告明确表示未能对随机子空间版本证明类似问题）；论证针对监督标量输出问题、部分结果先在单隐层无偏置网络证明再推广，不直接否定平坦性与泛化在特定参数化下的经验相关性。

[原文](https://arxiv.org/pdf/1703.04933)
