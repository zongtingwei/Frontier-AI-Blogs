---
article_id: cad0c838292bde8c5491
source_content_hash: 5811cb7aaf3e456a95214113a2add17424df36500d8e283ea94a4af9d7c1f3ed
generated_at: '2026-11-13T15:46:00+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 5811cb7aaf3e456a9521
source_anchor: conditioning on the entire demonstration starts to outperform conditioning
  on the
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:46:00+00:00'
  source_content_hash: 5811cb7aaf3e456a95214113a2add17424df36500d8e283ea94a4af9d7c1f3ed
---

# 单次示范模仿学习：通过注意力泛化到新任务

报告提出单次示范模仿学习框架：训练时配对同一任务的两条示范，以一条示范和另一条中的当前观测预测动作；测试时仅提供新任务的一条成功示范，策略便尝试在不同初始条件下执行，网络由示范、上下文和操作三个模块组成，通过时间注意力与积木间注意力处理变长输入，并随机丢弃95%的示范时间步以降低计算量。积木堆叠实验包含140个训练任务、43个测试任务，每个任务涉及2至10块积木，训练任务各收集1000条脚本轨迹，评估则在每个任务的100种配置下使用未见示范，主要结果采用10次下采样的动作分布集成。报告发现，加噪轨迹训练的行为克隆与DAGGER表现接近，完整轨迹在较复杂任务上通常优于仅看终态，例如六阶段测试任务中DAGGER成功率为50.6%，终态条件为35.9%；但八阶段任务中DAGGER和行为克隆仅为18.0%和24.0%，多数失败与不可恢复的操作失误有关，尚不能据此推断通用机器人能力。

**阅读价值：**为研究示范条件策略提供可复用的训练配对方式、变长对象注意力结构及分层泛化评估方案；完整轨迹、阶段快照和终态的对照有助于判断中间过程信息是否值得额外计算成本。

**证据与限制：**主要证据来自结构化积木位置和夹爪状态输入，图像示范与更广任务分布仍属未来工作；单次示范指测试时条件输入，训练仍依赖大量示范。快照基线额外获得阶段划分，完整轨迹也并非所有难度下最优，训练曲线中的单阶段评估不能代表完整任务泛化。

[原文](https://arxiv.org/pdf/1703.07326)
