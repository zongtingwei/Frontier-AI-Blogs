---
article_id: 742727b72450844e0d83
source_content_hash: 7a3bf593eb37aecb5f7857b1cd16125d8f2556a293194cc034d24826bad3b6e5
generated_at: '2026-11-16T11:12:39+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 7a3bf593eb37aecb5f78
source_anchor: Our results demonstrate that a combination of simulation and real-world
  data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:38+00:00'
  source_content_hash: 7a3bf593eb37aecb5f7857b1cd16125d8f2556a293194cc034d24826bad3b6e5
  reading_scope: full_text
---

# RGB-Stacking：面向视觉机器人多物体堆叠的基准

RGB-Stacking 要求机械臂在 20 秒内把红色物体堆到蓝色物体上，绿色物体作为干扰，并以五组不同几何物体测试抓取、翻转、平衡和精确对齐。流程分三阶段：用 MPO 在模拟器状态上训练教师，再用图像和本体感觉、域随机化及蒸馏训练视觉策略，最后以真实机器人数据按 CRR 离线改进。技能掌握最终由模拟 79%、真实零样本 68% 提升至真实 82%；技能泛化在真实机器人为 54%，手写脚本基线为 51%。团队当时开放模拟环境、实机设计、3D 打印模型及机器人工具库。

**阅读价值：**提供可复现的任务划分、三阶段训练管线和实体环境设计，适合研究多物体操作、仿真到现实迁移及离线策略改进，并作为新物体泛化基线。

**证据与限制：**结果限于五组测试物体和该实验配置；掌握与泛化之间仍有明显差距，新物体泛化尚未解决。论文预印本和官方结果不构成其他机器人、物体或现实场景的普遍性能保证。

[原文](https://deepmind.google/blog/stacking-our-way-to-more-general-robots)
