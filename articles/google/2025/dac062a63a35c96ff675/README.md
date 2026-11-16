# WeatherNext 2 发布：谷歌最先进的天气预报模型

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-11-17

Google DeepMind 与 Google Research 推出 WeatherNext 2，官方称其为当时最先进、最高效的预报模型：生成预报快8倍、分辨率可细至1小时，单次 TPU 推理不到一分钟可从单一起点预测数百种天气情景。其核心是基于 Functional Generative Network（FGN）的方法，在函数空间注入噪声产生一致的预报变化，仅以 marginals 训练却能在 joints 预测上表现良好。官方数据显示其在99.9%的变量（温度、风、湿度等）和提前期（0-15天）上超过此前的 WeatherNext。数据已在 Earth Engine 和 BigQuery 提供，并在 Vertex AI 开放早期访问，Search、Gemini、Pixel Weather 和 Maps Platform Weather API 已接入该技术。

### 用途

了解 FGN 方法生成概率集合预报的原理及其在 heat、风电出力等 joint 预测中的应用，以及获取预报数据的平台入口。

### 证据与限制

性能对比为官方自报的 CRPS 评估，基于与自家 WeatherNext Gen 的比较；博客未提供与第三方模型的对照结果。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/weathernext-2)
