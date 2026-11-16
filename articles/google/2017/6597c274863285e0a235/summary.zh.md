---
article_id: 6597c274863285e0a235
source_content_hash: a6d9a12f5d99662eafd6af2bc02d3ef426f4243d1e0a702dd01fcd8cc902b05e
generated_at: '2026-11-16T11:21:26+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: a6d9a12f5d99662eafd6
source_anchor: A recurrent neural network then tied together the chunks and produced
  a continual prediction
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:25+00:00'
  source_content_hash: a6d9a12f5d99662eafd6af2bc02d3ef426f4243d1e0a702dd01fcd8cc902b05e
  reading_scope: full_text
---

# 研究团队用 TensorFlow 识别新西兰保护区鸟鸣

博客介绍研究团队分析新西兰 Zealandia 保护区周边50个地点、三年间采集的数万段录音，以了解 Hihi、Tīeke 和 Kākāriki 三类鸟的活动。系统将录音切成一分钟片段并转为声谱图，再由卷积神经网络处理不足一秒的小块，循环神经网络串联这些小块，连续预测鸟类出现情况；团队通过反复测试、验证和再训练应对标签不足、环境噪声与重叠鸣叫。

**阅读价值：**为被动声学监测提供从录音、声谱图到时序预测的方法参考，可辅助整理物种出现记录，并为保护行动的空间安排提供线索。

**证据与限制：**文章未报告识别准确率、独立测试集或种群数量估计误差；结果仍属早期，保护组织当时仅在探讨应用，尚未证明保护成效或跨项目泛化能力。

[原文](https://blog.google/innovation-and-ai/technology/ai/machine-learning-gives-environmentalists-something-tweet-about)
