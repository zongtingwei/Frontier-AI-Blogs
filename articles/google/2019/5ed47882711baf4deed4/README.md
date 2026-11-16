# 首个AI驱动Google Doodle以巴赫风格生成和声

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-03-21

博客介绍当时为纪念巴赫生日推出的首个AI驱动Google Doodle：用户写入旋律后，系统以巴赫风格配置和声，并提供熟悉曲调的改写示例和摇滚风格试听。Magenta的Anna Huang开发可处理旋律和声、片段衔接和从零作曲的Coconet，再用306首巴赫众赞歌和声训练；PAIR的TensorFlow.js支持浏览器内运行，设备不够快时改由Google当时的新TPU在数据中心执行，官方称这是首个以此方式使用TPU的Doodle。

### 用途

可用于理解专用音乐数据如何定制生成模型，以及浏览器端推理与数据中心TPU回退相结合的部署方式。

### 证据与限制

文章仅介绍互动演示和系统实现，未给出和声质量或与巴赫作品相似度的定量评估；个性化训练基于四声部众赞歌，不能据此推断其他音乐场景的效果。

[原文](https://blog.google/innovation-and-ai/products/honoring-js-bach-our-first-ai-powered-doodle)
