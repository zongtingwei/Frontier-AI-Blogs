---
article_id: 0ae7129d131617821ef9
source_content_hash: 6f317bd9ff07101c1c95ce83931c9ce1aad6fe578a187232af651c7227ab5932
generated_at: '2026-12-16T16:47:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6f317bd9ff07101c1c95
source_anchor: reframes the central challenge of multi-task navigation as observation
  context modelling rather than
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T16:47:37+00:00'
  source_content_hash: 6f317bd9ff07101c1c95ce83931c9ce1aad6fe578a187232af651c7227ab5932
  reading_scope: full_text
---

# Qwen-RobotNav 技术报告：可配置观测上下文的智能体导航模型

报告介绍 Qwen-RobotNav，一个基于 Qwen3-VL 的可扩展导航模型，把多任务导航的核心问题归结为观测上下文建模而非架构设计。模型通过参数化接口提供两类控制：任务模式（VLN、PointNav、ObjNav、Tracking）和可控观测参数（视觉 token 预算 B 2048–4096、时间衰减 γ、相机权重等），按权重将 token 分配到各相机与时间步；训练时对所有参数随机化，使模型在推理时可被外部规划器任意重配置，无需对 Qwen3-VL 主干做架构改动。相机与时间身份用自然语言标签表达，动作头为 4 层 MLP，输出 8 个 (x,y,θ) 航点。训练数据共 15.6M 样本，含 85% 导航轨迹数据（覆盖指令跟随、点目标导航、物体搜索、目标跟踪、自动驾驶五个任务族，含 nuScenes/OpenScene 约合 3.2M 驾驶实例和 T2V 生成管线产出的 40K 样本）与 15% 视觉语言推理数据；报告指出纯轨迹训练会使模型退化为反应式动作序列映射器，共训可避免该退化。8B 模型训练耗 2,816 H100 GPU 小时。评测上，VLN-CE RxR Val-Unseen 全景设置 76.5% SR，EVT-Bench 单目标跟踪 90.0% TR，NAVSIM 91.4 PDMS（4B，依赖历史自车状态先验，去除先验降至 79.5）；构建的双层智能体系统（上层规划器 Qwen3.6-Plus 分解子目标）在 HM-EQA 达 76.7 SR、EXPRESS-Bench 79.27 LLM Score，导航等效步数显著减少。模型从 2B 到 8B 呈现正向扩展，并在真实四足机器人上零样本完成 21.78 m 语言导航与开放任务（如确认咖啡店遗留绿伞）。

**阅读价值：**可了解统一导航基础模型的工程做法：推理时可重配置的观测 token 分配算法、训练时随机化以支持零样本配置切换、85/15 轨迹与视觉语言共训策略，以及导航模型作为上层智能体可调用工具（任务模式+观测配置+证据笔记本）的系统设计。数值结果可用于与 NavFoM、ABot-N0、TrackVLA++ 等基线对比；消融部分给出 token 预算与 γ 对 SR/SPL/nDTW 的量化影响。

**证据与限制：**所有结果为报告自报的模拟基准与厂商部署测试：NAVSIM 成绩依赖真实历史轨迹先验（报告标注‡）；AlpaSim 零试闭环驾驶显著落后于专用模型（8B 得分仅 0.17，8B/4B 近距离遭遇率 22.0%）；真实机器人验证为少量展示性案例，非统计评测；EVT-Bench 上 SR（77.4/78.6）低于 ABot-N0 与 TrackVLA++，仅在 TR 上领先；token 分配算法被作者自述为经验性启发式。报告日期 2026 年 6 月，属官方技术报告，数据与部署表述以报告为准。

[原文](https://qianwen-res.oss-accelerate.aliyuncs.com/qwenrobot/papers/Qwen_RobotNav.pdf)
