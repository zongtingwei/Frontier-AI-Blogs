# Project Fetch：Claude 辅助训练四足机器狗取球的对照实验

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-11-12

Anthropic 将八名无机器人经验的员工随机分为有/无 Claude 两组，各操作一台四足机器狗完成取沙滩球任务，分三个难度递增阶段。Team Claude 完成任务更多、平均耗时约为无 Claude 组的一半，且是唯一接近实现自主取球目标的队伍；最大优势在连接机器狗及激光雷达等传感设备。无 Claude 组则Confusion表达率翻倍、提问多44%，部分子任务（写控制程序、定位）反而更快。

### 用途

了解 uplift 研究方法在机器人领域的应用实例，以及 AI 辅助在硬件连接、传感器数据获取等物理世界任务中的具体优势与短板（如并行探索导致的分心、颜色识别在绿草地上的失败）。

### 证据与限制

仅两组共八人、单日一次实验，样本极小；任务实际价值有限；参与者均为每日使用 Claude 的 Anthropic 员工，属便利样本；非 Claude 端到端机器人能力测试，结论仅具参考价值。

[原文](https://www.anthropic.com/research/project-fetch-robot-dog)
