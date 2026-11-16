---
article_id: acc0d4dca5e6e239d000
source_content_hash: b53b380e8f2cb016feb01fcc05d0132d49ad3bfd438719efb5150da4642b4d40
generated_at: '2026-11-16T15:44:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b53b380e8f2cb016feb0
source_anchor: achieving at least 2x better final performance than baselines
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:54+00:00'
  source_content_hash: b53b380e8f2cb016feb01fcc05d0132d49ad3bfd438719efb5150da4642b4d40
  reading_scope: full_text
---

# ReQueST报告：通过评估假设行为学习人类奖励目标

这份技术报告提出ReQueST（reward query synthesis via trajectory optimization）算法，用于在未知奖励函数和未知不安全状态的强化学习设置中交互式学习用户奖励模型。方法先用离线策略数据训练初始状态生成模型和前向动力学模型，再通过轨迹优化合成假设行为让用户标注奖励，并训练神经网络奖励模型；报告使用四种采集函数（最大化不确定性、最大化预测奖励以检测reward hacking、最小化预测奖励以安全探索不安全状态、最大化新颖性），并用正则化常数λ权衡查询的真实性与信息量。评测使用模拟用户在MNIST分类、状态二维导航和OpenAI Gym图像Car Racing三个域进行。报告结果称所学奖励模型可迁移到初始状态分布不同的新环境，最终性能至少比基线好2倍；在2D导航中能将100%不安全状态分类为不安全并部署不进入不安全状态的agent，基线agent失败率为75%；基线部署agent崩溃频繁，而本方法不实际访问不安全状态。奖励模型用状态转移分类器（good/unsafe/neutral）集成表示，部署时采用MPC模型式RL agent。

**阅读价值：**可用于了解通过生成模型合成假设查询来主动学习奖励模型的具体做法：四种采集函数的设计与组合、用集成分类器建模不确定性、以λ调节查询真实性与信息量、以及用MPC部署所学奖励模型。报告中的消融实验（去掉各采集函数后性能依域而异）和λ扫描结果对设计主动奖励学习实验有直接参考价值。

**证据与限制：**报告实验全部使用模拟用户（由真实奖励函数自动标注），未验证真实人类用户；三个实验域规模较小（MNIST、2D导航、Car Racing），不确定性能否外推到更复杂的真实环境；方法依赖可从离线数据学到的生成式动力学模型，报告自认这在复杂视觉环境中难以满足；Car Racing中直接优化式(6)会产生不可理解的查询，需额外正则化修改；部分设置（如导航训练/测试初始分布的人为移位）是特意构造的，属参考性研究结论。

[原文](https://arxiv.org/pdf/1912.05652)
