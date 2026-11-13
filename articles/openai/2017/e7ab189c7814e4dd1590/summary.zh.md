---
article_id: e7ab189c7814e4dd1590
source_content_hash: 16f879fbd50a35ab732728bf7a0586fd9d51edf695208d0be32c8ff1f175ba44
generated_at: '2026-11-13T15:45:54+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 16f879fbd50a35ab7327
source_anchor: We presented a novel approach to dynamics learning based
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:45:54+00:00'
  source_content_hash: 16f879fbd50a35ab732728bf7a0586fd9d51edf695208d0be32c8ff1f175ba44
---

# 时间片段模型：学习轨迹分布并用于预测与控制

报告以条件变分自编码器学习时间片段动力学，根据过去的状态、动作和计划中的未来动作预测整段未来状态分布，使用膨胀因果卷积构建自回归解码器，并另学动作片段先验，使轨迹优化在潜在空间中搜索，减少利用模型误差生成异常动作的问题。实验限于二维双关节机械臂仿真，涵盖基础到达、障碍碰撞和推物体场景，分别用基础环境的五百条及另外两种环境各五千条轨迹训练，采用十步片段和八维潜在空间；在一千条留出轨迹上评估预测，并对每项控制任务的一百个随机目标进行开环执行比较，报告片段模型在复杂碰撞环境中优于单步与 LSTM 基线，加入动作先验后执行回报和预测一致性最佳。离线策略优化最终达到与无模型策略梯度相近的表现，同时所需模型采样更少，在观测噪声和五步动作延迟条件下也优于基线；这些结果来自预先探索数据覆盖的仿真环境，尚未验证图像输入或真实机器人，且似然评估采用高斯拟合近似。

**阅读价值：**为动力学模型评估提供参考：同时检查长时预测、环境执行回报及预测与执行的差距，并检验动作先验能否减少优化器对模型误差的利用。

**证据与限制：**实验依赖平滑随机力矩在简单环境中获得足够探索覆盖；复杂环境的数据收集仍属后续工作。模型测试似然通过采样拟合高斯计算，基线的固定方差则在测试集上拟合；策略优化的采样比较还需区分模型样本、环境样本及预先收集的训练轨迹。

[原文](https://arxiv.org/pdf/1703.04070)
