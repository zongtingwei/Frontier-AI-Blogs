# 升级版WaveNet用于Google Assistant语音合成

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-10-04

DeepMind将原先生成原始音频波形但计算开销过大的WaveNet研究原型升级，并用于当时Google Assistant全平台的美式英语和日语语音，且运行于Google最新TPU云基础设施。新模型速度为原模型的1000倍，50毫秒可生成一秒语音，采样率由每秒16000提升至24000、样本位深由8位升至16位。美式英语语音I的MOS为4.347，人声对照为4.667；多说话人训练还可在目标声音数据较少时生成细腻语音。

### 用途

为文本转语音系统比较生成架构、实时部署指标、采样精度和多声音训练策略提供具体工程参考。

### 证据与限制

速度、音质和MOS均为团队报告，博客未展开听测样本、实验设计或统计区间；新模型研究论文当时尚待发表，结论不宜外推至其他语言和产品。

[原文](https://deepmind.google/blog/wavenet-launches-in-the-google-assistant)
