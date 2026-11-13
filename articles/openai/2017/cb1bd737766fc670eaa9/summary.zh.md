---
article_id: cb1bd737766fc670eaa9
source_content_hash: 771e81be4bb561d3fa4e4d90748c68caabff2f0631505c591272cf036150804e
generated_at: '2026-11-13T08:37:00+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b06c17c4dbc6a7
source_anchor: At training time, our algorithm is presented with pairs of demonstrations
  for a subset of all tasks.
validation: schema, Chinese text, exact source anchor, source version
---

# 单次示范模仿学习

文章摘要提出单次示范模仿学习元学习框架，目标是在不进行任务专属特征工程的情况下，根据一次示范适应新任务的不同实例。训练时，网络接收同一任务的一对示范，以其中一条完整示范及另一条轨迹的当前状态为输入，预测相应动作。测试时输入新任务的一次示范，利用软注意力支持对未见条件和任务的泛化；文章以不同积木堆叠方式解释这一设置。

**阅读价值：**为设计跨任务模仿学习的数据配对、条件输入与测试划分提供清晰框架，可帮助区分任务泛化和初始状态变化。

**证据与限制：**所给摘要未提供量化结果或真实机器人验证细节；从任意示范生成广泛稳健策略是作者展望，单次测试示范不意味着训练数据量少。

[原文](https://openai.com/index/one-shot-imitation-learning)
