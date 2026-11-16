---
article_id: bc5de69d563fe10efa6f
source_content_hash: 959d716b99fc05ecc567d7623dd7fbd72839a947011f932693863e5b64569c27
generated_at: '2026-11-16T11:05:48+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 959d716b99fc05ecc567
source_anchor: It requires 100x fewer simulated demonstrations to learn how to solve
  a task in simulation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:48+00:00'
  source_content_hash: 959d716b99fc05ecc567d7623dd7fbd72839a947011f932693863e5b64569c27
  reading_scope: full_text
---

# 机器人灵巧操作新进展：ALOHA Unleashed 与 DemoStart

博客介绍两项机器人灵巧操作研究。ALOHA Unleashed 基于 ALOHA 2 双臂遥操作平台，通过人类演示数据和类似 Imagen 的扩散方法预测机器人动作，使双臂机器人学会系鞋带、挂衬衫、修理机器人等任务。DemoStart 在 MuJoCo 仿真中用强化学习加渐进式课程训练多指手，所需仿真演示数量比真实世界学习少约100倍，仿真任务成功率超过98%，真实世界中立方体重定向与抓举成功率97%，插头插座任务64%。

**阅读价值：**机器人学习者可参考双臂模仿学习和仿真到现实迁移（域随机化、渐进课程）的具体技术路线，及其在 DEX-EE 三指手上的实测数据。

**证据与限制：**成功率数据限于博客报告的特定任务与硬件（DEX-EE、ALOHA 2），不代表通用灵巧操作能力；博客也承认机器人抓握的通用性仍远未达到人类水平。

[原文](https://deepmind.google/blog/advances-in-robot-dexterity)
