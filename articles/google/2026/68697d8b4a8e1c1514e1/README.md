# Google发布WeatherNext 3全球天气AI模型

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-03

博客介绍Google DeepMind与Google Research发布的WeatherNext 3，据Brightband独立实时评估为其称的迄今最先进准确的全球天气模型。该模型直接学习实时静止卫星数据，每小时生成预报：温度和湿度等关键地表变量达5公里分辨率，其他地表变量10公里，大气变量25公里，整体比WeatherNext 2（25公里网格、6小时间隔）精细约五倍。模型还直接训练于气象站观测数据以捕捉局地细节，基于NASA IMERG等数据改进降水预报（博客报告早期时效CRPS相对IMERG提升最高60%），并新增100米风速等可再生能源相关预测。

### 用途

了解该模型的技术架构（FGN网格transformer、实时卫星数据输入）、分辨率与预报频率提升细节，及其通过BigQuery、Earth Engine和Google产品获取数据的方式，可用于气象数据应用与能源规划参考。

### 证据与限制

降水精度提升为官方评测报告，对比基线由博客自行选择；官方声明大气始终存在不可预测性，正式天气预报和灾害预警仍应以当地气象机构为准；模型扩展计划以后续可用性为准。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/introducing-weathernext-3)
