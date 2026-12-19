---
article_id: 586f20cf7e17f9d70cac
source_content_hash: 1ab553dffc13006c57bbee52522b0bf397f77e9cef5af97b6769a28fc3b578ed
generated_at: '2026-12-19T06:33:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1ab553dffc13006c57bb
source_anchor: exceeds average human performance on Montezuma’s Revenge
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:50+00:00'
  source_content_hash: 1ab553dffc13006c57bbee52522b0bf397f77e9cef5af97b6769a28fc3b578ed
  reading_scope: full_text
---

# Random Network Distillation：基于预测奖励的强化学习探索方法

博客介绍OpenAI提出的Random Network Distillation（RND）探索方法：让智能体预测一个固定随机初始化神经网络在下一状态的输出，以预测误差作为内在探索奖励。由于预测目标确定且在预测器可表示范围内，该方法可避免此前基于下一状态预测方法遇到的noisy-TV问题。在蒙特祖玛复仇上，1024个rollout worker的大规模实验9次运行平均回报为10K、最好为14.5K，每次发现20至22个房间；较小规模的长期实验中有一次运行达到17.5K回报，通过第一关并找到全部24个房间，首次超过该游戏的平均人类水平。

**阅读价值：**可用于理解基于预测误差的内在奖励如何设计，以及如何用双价值头PPO分别处理内在与外在奖励流；博客还公开了可复现论文结果的参考实现，并说明实现细节（如特征饱和、奖励范围、bug修复）对性能的显著影响。

**证据与限制：**结果基于Atari类游戏的实验报告，属于官方自报成绩，不同实验规模和运行间差异明显；博客同时报告的与UC Berkeley合作的无环境奖励好奇心学习研究（在50多个环境测试）显示智能体在部分环境达成游戏目标，但行为水平参差不齐；未来方向仅为作者建议，属参考价值。

[原文](https://openai.com/index/reinforcement-learning-with-prediction-based-rewards)
