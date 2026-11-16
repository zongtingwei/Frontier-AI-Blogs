---
article_id: 2c417ac1bb96374ccb04
source_content_hash: a88b9a0e3cb7292ad0fa3a90f6d1281a77c005a9a9d871d2145534148e945df0
generated_at: '2026-11-16T15:49:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a88b9a0e3cb7292ad0fa
source_anchor: we achieve consistent learning of new behaviours. The resulting agent
  is able to score reward in every one of our
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:35+00:00'
  source_content_hash: a88b9a0e3cb7292ad0fa3a90f6d1281a77c005a9a9d871d2145534148e945df0
  reading_scope: full_text
---

# Open-Ended Learning Leads to Generally Capable Agents：XLand环境空间与开放式学习训练一般能力智能体技术报告

该报告介绍DeepMind构建的XLand环境空间：一个由程序化生成的3D物理世界（拓扑、物体、玩家、freeze/tag工具）与基于布尔谓词DNF形式定义的多人博弈组合成的庞大、多样且平滑的任务空间，涵盖竞争、合作及混合博弈。报告提出以“归一化分数分位数”刻画的迭代式改进度量，并设计三层学习流程：以V-MPO为核心、含GOAT目标注意力模块（利用Value Consistency性质）的深度强化学习，基于群体训练（PBT）的动态任务生成过滤过易/过难任务，以及跨代次的生成式训练（前两代用self reward-play促进探索，后续代最大化奖励，代间策略蒸馏并扩充对手池）。第五代智能体在测试集上达到95%参与率（人类可解任务100%参与）、10th分位数82%、中位数归一化分数112%，并在手工任务集上平均回报585（约为最优值65%的下界证明）；在Holdout的Hide and Seek、Capture the Flag、Tag等任务上展现零样本泛化。消融显示去掉动态任务生成导致约65%性能下降，去掉GOAT约30%，去掉PBT约20%。报告还观察到手写探针任务中涌现的工具使用、试错实验、选项切换等启发式行为，以及多智能体情景中冲突回避与合作倾向随训练增强。

**阅读价值：**适合研究多任务/多智能体强化学习、自动化课程学习、开放式学习系统的读者参考：报告给出可复现的动态任务生成过滤准则设计、基于Nash均衡归一化的分位数评估体系、GOAT架构细节与消融数据，可用于设计跨大规模任务空间的通用智能体训练流程，或借鉴XLand的任务空间形式化方法（世界拓扑图、博弈属性Lipschitz分析）。

**证据与限制：**结果均限于XLand仿真环境内的任务空间与held-out测试集，不能直接推断在真实世界或其他环境域的泛化能力；零样本失败案例（如需构建多重斜坡、引导跟随者等任务）表明智能体缺乏部分工具使用与心智理论能力；手工任务表现与参与率依赖具体阈值定义；微调实验（约30分钟/1亿步）仅在有限手工任务上验证；涌现行为的解释部分基于内部价值可视化，属作者假设性分析；智能体未感知奖励输入这一结论基于其架构设计而非独立验证。

[原文](https://arxiv.org/pdf/2107.12808)
