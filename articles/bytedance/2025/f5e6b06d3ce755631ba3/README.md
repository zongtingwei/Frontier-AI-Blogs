# 字节跳动 Seed 开源 UI-TARS-1.5 多模态 GUI 智能体

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-04-17

字节跳动 Seed 团队于 2025-04-17 宣布开源基于视觉-语言模型的智能体 UI-TARS-1.5，通过强化学习增强“先思考后行动”的高阶推理能力，可对电脑、手机系统及浏览器执行真实 GUI 操作。官方报告其在七个 GUI 基准上达到 SOTA，其中 ScreenSpotPro 准确率 61.6%，高于 Claude（27.7%）、CUA（23.4%）和此前最佳模型（43.6%）。模型还在 poki.com 的 14 个小游戏和 Minecraft（MineRL v1.16.5，仅视觉输入）中测试长程推理，并表现出随交互轮次增加而提升的推理时扩展性。

### 用途

可从 GitHub 获取开源代码，了解以强化学习驱动的“agent 模型”架构（感知、推理、记忆、动作一体化）及“think-then-act”策略；文中的 GUI 基准对比和游戏评测结果可作为评估 GUI 智能体能力的参考，其四种技术改进方向（视觉感知、System 2 推理、统一动作建模、自进化训练）对智能体设计有借鉴意义。

### 证据与限制

所有性能数据为字节跳动官方在特定基准（ScreenSpotPro、MineRL v1.16.5 等）上的自报评测结果，与实际应用效果可能存在差距；模型明确不针对深度研究类任务设计；博客未提供第三方独立验证，UI-TARS-1.5 定位为 UI-TARS-2.0 的预览版本。

[原文](https://seed.bytedance.com/en/blog/bytedance-seed-agent-model-ui-tars-1-5-open-source-achieving-sota-performance-in-various-benchmarks)
