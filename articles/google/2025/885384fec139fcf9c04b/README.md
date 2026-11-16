# AlphaEarth Foundations：稀疏标签下全球制图嵌入场模型技术报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/2a12ed725ea74157d0da12c5ef86689e713f486189998bb1cfa0cd7121b93c8a.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2025-09-10

报告介绍 AlphaEarth Foundations（AEF），一个地球观测嵌入场模型，将 Sentinel-1/2、Landsat 8/9、PALSAR-2、GEDI、ERA5-Land、GRACE、GLO-30、NLCD 及 Wikipedia/GBIF 文本等多源数据融合为约10平方米分辨率、64字节的年度嵌入场。架构采用 Space Time Precision（STP）编码器、时间条件摘要、von Mises-Fisher 瓶颈、batch uniformity 与教师-学生一致性及文本对比目标，训练了约1B与480M参数两个版本并采用后者；训练在512块 TPU v4 上进行56小时，基于约840万条视频序列、30多亿帧数据。评测用11个公开数据集构建的15项分类、回归与变化检测评估，与 CCDC、MOSAIKS、composites、SatCLIP、Prithvi、Clay 及 XY/XYZ/ViT 对照比较：max-trial 设置下 AEF 平均降低误差约23.9%，10-shot 与 1-shot 分别约10.4%与4.18%；仅在蒸发散（OpenET）回归中 AEF 是唯一 R²>0.2 的方法（R²=0.58±0.01），发射率回归 R²=0.72。报告还发布2017–2024年全球年度嵌入场图层（8-bit量化）、评估数据集与训练样本位置。

### 用途

为遥感与地球观测从业者提供可直接使用的低样本制图特征空间参考：在仅有几十到几百个标注样本时，可通过 kNN 或线性探针在发布的嵌入场上快速构建土地覆盖、作物、树种、变化检测及蒸散发/发射率估算等制图流程，避免自建大规模标注与训练管线；评估协议与消融结果也可作为地理空间基准设计的方法参考。

### 证据与限制

结果为报告自建的15项评估与 max-trial 等低样本设置下的对比，部分分类任务中 AEF 相对次优方法的优势未超出约90%置信区间；10-shot/1-shot 场景变异性极大，报告承认极端低样本通用性能仍是未解问题；US trees 评估显示 AEF 需远多于 SatCLIP 的训练观测；OpenET 与 ASTER GED 属于对现有模型产品的代理任务，非直接地面实测验证；嵌入场数据以2017–2024年发布版本为准，产品表述以报告当时为准。

[原文](https://arxiv.org/pdf/2507.22291)
