# 块稀疏权重 GPU 内核技术报告（OpenAI Blocksparse）

[OpenAI 报告目录](../../../../indexes/zh/openai/reports.md) · [原始 PDF](files/ecf084f288f8081c55937eb3be6f9712a14c4249157c5ad8d036a9bf8af964f9.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

报告由 Scott Gray、Alec Radford 和 Diederik P. Kingma 撰写，发布了面向块稀疏权重神经网络的高度优化 GPU 内核，包含块稀疏矩阵乘法与块稀疏卷积两类操作，封装为 Tensorflow ops 并可集成到其他框架。内核支持任意块大小，对 8×8、16×16、32×32 优化，块级稀疏模式完全可配置，支持 fp16/fp32，并附层归一化、dropout 等辅助操作。基准测试（NVIDIA Pascal Titan X、minibatch 32、块大小 32）显示相对 cuBLAS 的加速接近 1/(1−s/100)（s 为稀疏百分比），而基于 cuBLAS 分块与 cuSPARSE 的基线 GFLOPS 不超过约 50，报告内核通常快一到两个数量级。应用方面，报告用内核实现带深度更新与小世界（Watts-Strogatz、Barabási-Albert）连接的 Small-World LSTM：在 Amazon Reviews 字节级生成建模上，约 97% 稀疏、状态大小 18432 的稀疏模型达到 1.048 bits per byte，优于状态大小 3168 的稠密模型的 1.058；线性情感分类在 IMDB 文档级数据集上将错误率从 5.91% 降至 5.01%。在 PixelCNN++ 上以块对角（分组）卷积加深 4 倍并保持参数量近似不变，在 CIFAR-10 生成建模上得到 2.90 bits per dimension，报告称为当时文献最佳。

### 用途

帮助需要在 GPU 上高效训练或推理块稀疏线性层与卷积层的读者了解内核能力、API 形态与实测性能边界；报告中稀疏化配合加宽/加深网络且参数量近似的实验设置，可作为设计大状态 LSTM 或分组卷积模型的方法参考。

### 证据与限制

性能数据来自报告自述的特定硬件（Titan X、P100）、批量大小与块大小设置，其他硬件与配置下结果可能不同；Small-World LSTM 与情感分类结果基于 Amazon Reviews 等特定语料及自报对比基线，块稀疏卷积实验基于单一 PixelCNN++ 基准；内核发布于当时（TensorFlow ops 封装），后续框架与硬件兼容性未在报告中验证；学习稀疏结构等方向仅为报告提出的研究建议。

[原文](https://cdn.openai.com/blocksparse/blocksparsepaper.pdf)
