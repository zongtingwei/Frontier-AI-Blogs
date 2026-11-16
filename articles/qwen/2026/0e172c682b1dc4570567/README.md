# Qwen-VLA：统一操作、导航与跨机型的视觉-语言-动作模型

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-29

博客介绍 Qwen-VLA，一个基于 Qwen 多模态骨干的通用 Vision-Language-Action 模型，用动作解码器生成连续动作，统一机器人操作、视觉语言导航与跨机型控制。训练分四阶段：无图像的文本到动作预训练（T2A）、多模态联合持续预训练、SFT 分多任务与真机两条支线、以及在 SimplerEnv 中用 PPO 做闭环强化学习，产出 Qwen-VLA-Base 与 Qwen-VLA-Instruct。博客报告该模型在 LIBERO 达 97.9%、Simpler-WidowX 达 73.7%、RoboTwin-Easy/Hard 达 86.1%/87.2%，VLN-CE R2R Val-Unseen 成功率 57.5%，并在真实 ALOHA 双臂实验中预训练模型域内/OOD 成功率为 83.6%/76.9%。

### 用途

可用于了解通用 VLA 策略模型的数据构成（超 1 万小时公开操作轨迹、EgoDex 829 小时、约 720 万条文本到动作合成轨迹等）与四阶段训练方案，以及各操作与导航基准上通用模型与专用模型的量化对比，供具身智能模型设计参考。

### 证据与限制

操作基准成绩来自仿真评测；RL 仅在 SimplerEnv 进行；真机 ALOHA 与 DOMINO（26.6% 成功率）实验规模与场景由官方报告，动态任务与长程任务、失败恢复等博客承认仍属挑战，实际部署效果需独立验证。

[原文](https://qwen.ai/blog?id=qwenvla)
