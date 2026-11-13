---
article_id: c10a409137ce97239891
source_content_hash: 5274dabca893771a481f6142203f51c329a4581b3f8b19badccb7033c4a36d81
generated_at: '2026-11-13T15:47:55+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 5274dabca893771a481f
source_anchor: This work only focused on action adaptation. In the future
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:47:55+00:00'
  source_content_hash: 5274dabca893771a481f6142203f51c329a4581b3f8b19badccb7033c4a36d81
---

# 通过深度逆动力学模型实现仿真到真实机器人的动作迁移

报告提出用深度逆动力学模型适配仿真策略：先由源策略和模拟器计算期望的下一观察，再结合近期观察与动作历史生成目标环境动作；模型采用两个各含256单元的隐藏层，通过交替执行当前适配策略、采集带探索扰动的轨迹和监督训练更新，以提高数据与实际执行状态的匹配程度。仿真间实验覆盖Reacher、Hopper、Half-Cheetah和Humanoid，测试重力变化与执行器噪声，报告称该方法在接触丰富环境中优于输出误差控制和高斯动力学适配，加入历史通常减少达到专家表现75%所需的样本；部分强噪声Humanoid设置仅标为N/A，未报告达到该标准所需的样本数。真实机器人实验仅考察Fetch机械臂受弹力绳牵拉时的往复摆动，以10次试验的平均归一化轨迹距离衡量，方法为3.72%，PD控制器为4.49%；这些结果支持特定动力学差异下的动作适配，但前提是源轨迹在目标环境仍合理、两域受控自由度相同且观察可对应，视觉和深度观察的跨域适配尚未验证。

**阅读价值：**为复用已有仿真策略提供动作层适配方案，并展示如何通过贴近执行分布的数据采集和历史输入学习动力学差异；可参考其仿真奖励与实体轨迹误差分开评估的设计。

**证据与限制：**多数实验是仿真到仿真的迁移，实体证据限于Fetch的一类受扰摆臂任务；样本效率比较采用报告当时的从头学习参照，不能等同于全面计算成本比较。N/A的原因未说明，不能解释为未收敛或未达到性能标准。

[原文](https://arxiv.org/pdf/1610.03518)
