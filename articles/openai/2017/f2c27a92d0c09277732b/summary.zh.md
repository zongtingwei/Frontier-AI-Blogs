---
article_id: f2c27a92d0c09277732b
source_content_hash: bfc9bcc92d7bdb828c53871a96b58b273bf289320b241f6c6eb6c888b75468ce
generated_at: '2026-11-13T07:54:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2e8e01345af147
source_anchor: the agent receives only these third-person demonstrations, and is not
  provided a correspondence between teacher states and student states.
validation: schema, Chinese text, exact source anchor, source version
---

# 第三人称模仿学习

研究摘要提出无监督第三人称模仿学习，让智能体根据不同视角下教师完成任务的示范学习，而无需提供教师与学生状态之间的对应关系。方法利用域混淆学习不依赖特定域的特征，以减少第一人称示范数据的要求；作者报告在质点、机械臂到达目标和倒立摆三个简单环境中取得成功。

**阅读价值：**为利用观察他人的示范训练智能体提供研究参考，重点在于处理视角差异和缺少跨域状态配对的问题。

**证据与限制：**“无监督”仍以教师示范为输入；验证限于简单目标和简单环境，摘要未给出性能数值，也未证明适用于复杂真实视频。

[原文](https://openai.com/index/third-person-imitation-learning)
