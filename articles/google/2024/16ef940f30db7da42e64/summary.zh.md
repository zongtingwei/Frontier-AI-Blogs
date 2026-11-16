---
article_id: 16ef940f30db7da42e64
source_content_hash: c08cd620961499f20faada54f71813e22d1639178281e480ef5cd8a494bc4abe
generated_at: '2026-11-16T11:11:56+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: c08cd620961499f20faa
source_anchor: In extensive real-world evaluations over seven months, the system safely
  orchestrated as many
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:56+00:00'
  source_content_hash: c08cd620961499f20faada54f71813e22d1639178281e480ef5cd8a494bc4abe
  reading_scope: full_text
---

# AutoRT、SARA-RT 与 RT-Trajectory 推进机器人研究

AutoRT 用视觉语言模型理解场景、由大语言模型提议并选择任务，七个月内在办公楼协调最多20台、累计52台机器人，收集77,000次试验和6,650项任务，并配合任务禁令、关节限力及人工急停。SARA-RT 以 up-training 将注意力从二次复杂度转为线性，最佳模型比 RT-2 准确率高10.6%、速度快14%。RT-Trajectory 在训练视频叠加夹爪二维轨迹，在41个未见任务上成功率63%，RT-2 为29%。

**阅读价值：**三项工作分别提供扩大真实机器人数据采集、降低 Transformer 控制开销和复用运动轨迹信息的实现路径，便于按数据、速度或泛化瓶颈选型。

**证据与限制：**数据来自特定办公楼和受监督安全条件，不能证明家庭自主使用安全；速度与成功率是所报模型和任务上的实验结果，三者整合仍属未来愿景。

[原文](https://deepmind.google/blog/shaping-the-future-of-advanced-robotics)
