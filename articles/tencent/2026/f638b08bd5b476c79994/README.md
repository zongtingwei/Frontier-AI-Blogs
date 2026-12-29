# 腾讯混元 Hypa：用数字智能体框架驱动机器人

[腾讯混元 博客索引](../../../../indexes/zh/tencent/README.md) · [按年份浏览](../../../../indexes/zh/tencent/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-28

腾讯混元团队博客介绍 Hypa（Hunyuan Physical Agent）框架，主张机器人使用智能体（RUA）可直接建立在 Claude Code、Codex 等编码智能体之上，通过 /spec、/status、/observe、/act、/finish 五个工具接口连接物理世界，不提供特权仿真信息。团队还构建 AutoRoboTask 流水线合成仿真环境与轨迹，对 Hy4 Base 用 10 万条 RUA 轨迹后训练出 Hy4-Hypa；在 RoboDojo 与 RoboTwin 2.0 两个基准上，平均成功率从 34.0% 升至 64.7%，单任务平均成本从 1.28 美元降至 0.52 美元。消融实验显示相机标定信息比深度图和额外几何工具更重要。

### 用途

可用于了解如何以最小工具接口复用编码智能体执行机器人操作任务，以及用编码智能体自动合成可验证结果的仿真环境和训练轨迹的流水线设计；其消融结果对构建 RUA 系统时选择接口信息有直接参考意义。

### 证据与限制

结果主要来自仿真基准（RoboDojo、RoboTwin 2.0 C2R、RoboCasa365），博客自述尚未在真实机器人上评估；性能与成本数据为官方自报，测试限定了回合数、时间与图片数量等条件，跨机器人迁移实验训练数据均为固定基座双臂桌面任务。

[原文](https://hunyuan.tencent.com/hypa)
