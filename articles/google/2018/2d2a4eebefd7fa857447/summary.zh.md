---
article_id: 2d2a4eebefd7fa857447
source_content_hash: 48cb73e7a5aeb38127f149400095e6a8d13e81dab0af7450064ab71703ffe154
generated_at: '2026-11-16T11:12:33+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 48cb73e7a5aeb38127f1
source_anchor: Our agent navigates in visually diverse environments, without having
  access to the map of the environment
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:33+00:00'
  source_content_hash: 48cb73e7a5aeb38127f149400095e6a8d13e81dab0af7450064ab71703ffe154
  reading_scope: full_text
---

# 无需地图学习城市导航

研究使用Google Street View第一人称照片和深度强化学习训练智能体，仅凭视觉像素及目标经纬度，在伦敦、巴黎和纽约等城市尺度的全景环境中导航，不能查看地图或GPS定位。网络由视觉卷积模块、记忆环境并表示当前位置与目标的城市专属循环模块，以及可跨城市复用的策略模块组成。迁移到新城市时冻结视觉和策略网络，只训练新的城市专属通路，以保留已学知识。

**阅读价值：**该模块化设计为视觉导航、跨环境迁移和避免遗忘提供了具体架构参考，也可用于研究无显式地图的目标导向行为。

**证据与限制：**研究针对导航而非驾驶，未使用交通信息或建模车辆控制，也不是实地机器人部署；博客未给出成功率等量化结果，街景操作仅包括原地旋转和前往下一全景。

[原文](https://deepmind.google/blog/learning-to-navigate-in-cities-without-a-map)
