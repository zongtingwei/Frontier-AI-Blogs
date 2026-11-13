---
article_id: 6324fd866141c7ac81b8
source_content_hash: af825950b08924ddda828c3bc09e629df48d73976fbd864e6bef84ba8ce68ed8
generated_at: '2026-11-13T15:45:54+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: af825950b08924ddda82
source_anchor: policies are able to adapt to significant calibration error.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:45:54+00:00'
  source_content_hash: af825950b08924ddda828c3bc09e629df48d73976fbd864e6bef84ba8ce68ed8
---

# 通过动力学随机化将机器人控制从仿真迁移到实体机械臂

报告研究七自由度 Fetch 机械臂推圆盘任务，在 MuJoCo 中随机化连杆质量、关节阻尼、圆盘摩擦、控制器增益、动作间隔及观测噪声等95个参数，结合稀疏二元奖励、事后经验回放和循环确定性策略梯度训练；LSTM 从状态与动作历史隐式推断动力学，只有训练期价值网络接收真实仿真参数，策略部署前不在实体机器人上训练。报告中，LSTM 在仿真和实体上的成功率分别为0.91±0.03与0.89±0.06，实体测试为28次，而未做随机化的前馈策略在10次实体测试中均失败；固定动作间隔或移除观测噪声后，实体成功率分别降至0.29±0.11和0.25±0.12，显示延迟与传感误差建模在该任务中的作用。改变圆盘底部接触条件后，LSTM 成功率为0.91±0.04，但验证仅覆盖有限范围内的推物任务，圆盘位置依靠动作捕捉系统获取，且仿真与实体评估回合分别为100和200步，结果不代表通用视觉操作能力。

**阅读价值：**为设计仿真到实体迁移实验提供参考：可比较记忆策略与前馈策略，分别消融控制延迟、观测噪声和物理参数随机化，并将仿真表现与有限实体试验分开报告。

**证据与限制：**实体样本量较小，各模型试验次数不同，成功判据为回合结束时圆盘距目标不超过7厘米；训练约使用一亿条样本，并非低数据量训练。报告尚未验证更广泛任务、视觉输入或任意未见动力学条件下的迁移。

[原文](https://arxiv.org/pdf/1710.06537)
