# 通过人类偏好反馈训练强化学习系统

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-06-12

DeepMind与OpenAI当时展示一种由非专家通过比较短视频片段来训练奖励预测器、再训练强化学习智能体的方法，无需预先写出目标。部分任务约30分钟反馈即可训练，模拟机器人后空翻约用900条反馈，操作者通常只需查看约0.1%的智能体行为；系统在Enduro达到超人类结果，并能学习伴行等环境外目标。但Qbert和Breakout等任务失败，过早停止反馈还会导致奖励预测失真和奖励破解。

### 用途

展示了把目标学习与行为学习分离的具体流程，可用于研究人类偏好强化学习及其反馈成本、纠错能力和安全失效模式。

### 证据与限制

证据限于Atari和模拟机器人任务；数百至数千对片段仍构成负担，尚不能直接推广到现实复杂问题，部分游戏失败及奖励破解也未解决。

[原文](https://deepmind.google/blog/learning-through-human-feedback)
