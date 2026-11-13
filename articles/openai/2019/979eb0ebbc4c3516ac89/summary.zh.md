---
article_id: 979eb0ebbc4c3516ac89
source_content_hash: 32bd058ca6302ecb722f70d2110b0530f571a2ccbad8143a0d3b394e33c987ef
generated_at: '2026-11-13T15:44:04+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 32bd058ca6302ecb722f
source_anchor: In words, we wish to minimize class loss while maximizing domain confusion.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:04+00:00'
  source_content_hash: 32bd058ca6302ecb722f70d2110b0530f571a2ccbad8143a0d3b394e33c987ef
---

# 第三人称模仿学习：通过域混淆从不同视角示范中学习策略

报告研究智能体如何从不同视角或外观环境中的图像示范学习任务，无需提供教师与学生状态的对应关系：方法在生成对抗模仿学习中加入共享特征提取器、行为分类器和域分类器，通过反转域分类损失的梯度，学习保留任务信息而弱化环境差异的特征，并将当前与未来帧联合用于行为判断，再以分类信号驱动 TRPO 策略更新。实验覆盖 MuJoCo 中的质点到达、双自由度机械臂到达和倒立摆平衡，分别改变相机角度、目标颜色、臂长或摆杆颜色，五次试验的平均学习曲线显示三项任务均能获得合理策略；消融表明域混淆对表现关键，多时间步输入带来较小改善，第三人称方法仍逊于第一人称模仿，但直接迁移第一人称策略明显失败。报告同时指出训练初期不稳定，域混淆权重过高会破坏任务信息、过低则难以消除域差异，跨帧间隔也没有各任务通用的最优值；倒立摆改变视角时出现失败，而且所谓无监督仅指无需跨域状态对应，训练仍使用带成功或失败类别及域标签的示范。

**阅读价值：**为从跨视角视频学习奖励或代价函数提供可复现的研究参考，适合用来分析视觉域差异、时间信息和对抗特征学习各自的作用；其消融与失败案例可帮助设计跨环境模仿学习的基线和适用范围测试。

**证据与限制：**证据限于三个简单仿真任务，未验证真实机器人、人类视频或复杂长程操作。方法需要专家域中的成功与失败示范，并非完全无标签学习；对视角变化、域混淆权重和跨帧间隔敏感，不能将局部实验结果推广为任意视角下的可靠模仿能力。

[原文](https://arxiv.org/pdf/1703.01703)
