# 利用 CLIP 潜在表征进行分层文本条件图像生成

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-04-13

研究提出两阶段图像生成模型：先由文本生成 CLIP 图像嵌入，再通过以该嵌入为条件的扩散解码器生成图像。作者报告，显式生成图像表征可提高多样性，同时仅轻微影响写实性和文本匹配度，并支持保留语义与风格的图像变体及零样本文本引导编辑；在先验模型比较中，扩散模型比自回归模型计算效率更高、样本质量更好。

### 用途

为理解文本、图像表征与图像生成之间的分层设计提供参考，也有助于分析多样性与内容保持的取舍。

### 证据与限制

所给摘要没有具体评测数值、数据集或失败案例；先验模型优劣结论限于文中实验比较，不能扩展为所有生成任务的普遍规律。

[原文](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents)
