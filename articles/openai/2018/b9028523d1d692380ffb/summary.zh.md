---
article_id: b9028523d1d692380ffb
source_content_hash: 2615eade9ece55d2325f6d6e9121fa025f196d504af2d0cffc08e00753a56b8c
generated_at: '2026-11-13T07:52:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9053809617a4d8
source_anchor: The majority of our paper analyzes debate as a concept; the experiments
  above are quite preliminary.
validation: schema, Chinese text, exact source anchor, source version
---

# 通过辩论辅助 AI 安全监督

文章提出让两个智能体辩论、由人类裁判判断胜负的监督思路，希望把复杂分歧逐步缩小为人类可核查的事实。在 MNIST 概念验证中，裁判实际是预训练分类器；双方预先声明答案并交替展示共六个像素，使准确率从随机像素条件下的 59.4% 提升至 88.9%。文章另介绍供人类参与图像辩论的原型网站。

**阅读价值：**为研究如何利用对抗论证筛选证据、扩展有限监督者的判断能力提供概念框架和可简化测试的实验设计。

**证据与限制：**实验非常初步，尚未验证强大 AI 的自然语言辩论或价值对齐。方法不保证真实陈述、最优博弈或鲁棒性，也可能受到裁判偏见及额外计算成本影响。

[原文](https://openai.com/index/debate)
