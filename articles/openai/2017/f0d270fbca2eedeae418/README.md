# OpenAI 发布块稀疏 GPU 内核

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-12-06

博客介绍一组针对块稀疏权重网络的高性能 GPU 内核，支持全连接层和卷积层（仅输入输出特征维度稀疏），针对 8x8、16x16、32x32 块大小优化，计算与存储成本只与非零块数量成比例。官方报告在 NVIDIA Titan X Pascal、CUDA 8、12288 隐藏单元、32x32 块、minibatch 32 的设置下，相较 cuBLAS 可获得数个数量级的加速，且比 cuSPARSE 更快。作者用它构建小世界连接的 LSTM，训练了近两万个隐藏单元（约同等参数稠密网络的 5 倍宽）：IMDB 文档级情感分类错误率从 5.91% 降至 5.01%，字符级语言建模 bits-per-character 从 1.059 降到 1.048（约 1 亿参数），PixelCNN++ 改用稀疏卷积后 CIFAR-10 的 bits-per-dimension 从 2.92 降至 2.90。

### 用途

了解块稀疏线性运算的 GPU 实现思路、稀疏度与加速比的关系，以及小世界稀疏连接在宽 LSTM、情感表征学习和图像生成建模上的具体实验数字，可作为稀疏架构设计的参考。

### 证据与限制

博客发布的初始结果，作者明确称其“有前景但非定论”；加速数据基于当时特定 GPU、CUDA 版本和测试配置；文中研究方向部分（如训练后剪枝、学习稀疏结构）仅为建议，属参考价值而非已验证结论。

[原文](https://openai.com/index/block-sparse-gpu-kernels)
