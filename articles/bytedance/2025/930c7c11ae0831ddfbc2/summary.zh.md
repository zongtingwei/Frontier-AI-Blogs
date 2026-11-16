---
article_id: 930c7c11ae0831ddfbc2
source_content_hash: 096cd11db38e64fb6df8ea872b39a423b3fd442af6036310394b15401c463e57
generated_at: '2026-11-16T08:43:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 096cd11db38e64fb6df8
source_anchor: joint audio-visual generation, capable of executing a range of tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:48+00:00'
  source_content_hash: 096cd11db38e64fb6df8ea872b39a423b3fd442af6036310394b15401c463e57
  reading_scope: full_text
---

# 字节跳动发布音视频联合生成模型 Seedance 1.5 pro

博客介绍 Seedance 1.5 pro 正式发布，在 Seedance 1.0 纯视觉生成基础上加入联合音视频生成能力，支持文生视频与图生视频，并强调音画同步、电影级镜头控制（长镜头、希区柯克变焦）、多语言与方言（含四川话、粤语）语音生成及环境音效分层。架构上采用基于 MMDiT 的统一多模态框架，经 SFT 与面向音视频的 RLHF 后训练，并通过多阶段蒸馏与量化并行实现端到端超10倍推理加速。官方自建 SeedVideoBench 1.5 基准评测称其在提示遵循、音画同步、音频质量等维度处于行业前列。

**阅读价值：**了解音视频联合生成模型的架构设计（MMDiT、多阶段数据管线、音视频 RLHF、蒸馏加速）与官方评测维度设置；其文生/图生视频提示词示例可作为编写视频生成 prompt 的参考；模型卡与主页链接可用于进一步查证。

**证据与限制：**评测为厂商自建基准（SeedVideoBench 1.5）且评分标准由该团队与导演共同制定，属企业自报结果，缺乏第三方验证。官方承认运动稳定性、多角色对话、歌唱场景及复杂运动中的物理稳定性仍有不足；京剧示例也说明唱腔、妆容与传统标准差距明显。架构与数据细节以模型卡为准，博客描述较为概括。

[原文](https://seed.bytedance.com/en/blog/sound-and-vision-all-in-one-take-the-official-release-of-seedance-1-5-pro)
