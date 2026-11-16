# 研究团队用 TensorFlow 识别新西兰保护区鸟鸣

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-11-30

博客介绍研究团队分析新西兰 Zealandia 保护区周边50个地点、三年间采集的数万段录音，以了解 Hihi、Tīeke 和 Kākāriki 三类鸟的活动。系统将录音切成一分钟片段并转为声谱图，再由卷积神经网络处理不足一秒的小块，循环神经网络串联这些小块，连续预测鸟类出现情况；团队通过反复测试、验证和再训练应对标签不足、环境噪声与重叠鸣叫。

### 用途

为被动声学监测提供从录音、声谱图到时序预测的方法参考，可辅助整理物种出现记录，并为保护行动的空间安排提供线索。

### 证据与限制

文章未报告识别准确率、独立测试集或种群数量估计误差；结果仍属早期，保护组织当时仅在探讨应用，尚未证明保护成效或跨项目泛化能力。

[原文](https://blog.google/innovation-and-ai/technology/ai/machine-learning-gives-environmentalists-something-tweet-about)
