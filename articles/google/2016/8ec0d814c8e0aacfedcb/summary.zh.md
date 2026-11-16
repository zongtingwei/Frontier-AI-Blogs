---
article_id: 8ec0d814c8e0aacfedcb
source_content_hash: 22f3d5a3fd9ee64add76f91d03b58ff791d8b4cb2ce7dc7247ee8610afb48d63
generated_at: '2026-11-16T15:45:24+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 22f3d5a3fd9ee64add76
source_anchor: DeepMind Lab is a first-person 3D game platform designed for research
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:45:24+00:00'
  source_content_hash: 22f3d5a3fd9ee64add76f91d03b58ff791d8b4cb2ce7dc7247ee8610afb48d63
  reading_scope: full_text
---

# DeepMind Lab：基于Quake III引擎的3D强化学习研究平台技术报告

报告介绍DeepMind Lab，一个基于id software Quake III Arena引擎（ioquake3版本）构建的第一人称3D游戏平台，用于通用人工智能和机器学习系统研究。平台提供强化学习API，每步输出奖励、RGB/RGBD像素观测及可选速度信息，动作空间包括三维移动、两个轴的视角控制和激光标签射击；交互采用锁步模式，按用户指定帧率推进。内置四类示例关卡：静态地图水果采集、静态与随机目标迷宫导航、每回合即时生成迷宫的程序化导航（限时三分钟），以及与内置AI机器人对抗的激光标签关卡，后者部分关卡随机生成机器人颜色纹理以防依赖颜色检测。平台支持Linux，提供C API、Python绑定和Lua关卡API，并支持文本文件定义地图。性能测试（6核Intel Xeon 3.50GHz CPU、NVIDIA Quadro K600 GPU）显示GPU渲染下nav_maze_static_01在84x84分辨率达996.6帧/秒，320x240达950.0帧/秒。报告称早期版本已用于开发异步强化学习方法、无监督辅助任务和导航研究。

**阅读价值：**了解该3D研究平台的架构设计、观测/动作接口、内置任务类型和运行性能基准，可用于判断它是否适合智能体导航、探索与视觉强化学习类研究，以及如何用Lua和文本关卡API自定义任务。

**证据与限制：**报告发布于2016年12月，内容为当时平台状态；性能基准仅基于随机动作代理在两个典型关卡和特定硬件上的测试，结果随分辨率与关卡变化。机器学习研究结论引自其他论文，报告本身未给出新训练结果。平台仅支持Linux。

[原文](https://arxiv.org/pdf/1612.03801)
