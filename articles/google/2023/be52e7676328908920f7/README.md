# GraphCast：更快更准的AI全球中期天气预报模型

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-11-14

博客介绍DeepMind发表于Science的GraphCast模型：基于图神经网络（GNN），用ECMWF ERA5的40年再分析数据训练，在0.25度（赤道约28公里）分辨率上预测温度、风速、气压等变量，以6小时步进滚动可预报未来10天。在1380个测试变量和预报时长上超过90%优于ECMWF金标准HRES，仅限对流层时达99.7%；单块TPU v4上生成10天预报不到一分钟，而传统HRES需数百台超级计算机数小时。模型代码已开源，ECMWF已在其网站上试运行。

### 用途

研究者可了解基于机器学习的天气预报系统架构（GNN、输入仅需6小时前与当前两时刻天气状态）、与数值天气预报的性能对比数据，以及气旋追踪、大气河流和极端高温识别的扩展应用；开源代码可直接复用。

### 证据与限制

性能数据来自论文指定的测试评估；GraphCast训练依赖ERA5再分析数据（其本身基于传统NWP），极端事件识别能力未经针对性训练而是事后分析发现，模型对气候变化下新天气型态的适应性取决于未来数据质量。

[原文](https://deepmind.google/blog/graphcast-ai-model-for-faster-and-more-accurate-global-weather-forecasting)
