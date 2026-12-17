---
article_id: a51b48a9155ccfe70ab4
source_content_hash: ddc0c2a8daf91a6c336aa844e699386025bfca5dedebeba9c990af56d7b5846f
generated_at: '2026-12-17T05:39:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ddc0c2a8daf91a6c336a
source_anchor: Red teamers had access to the Sora product with various iterations
  of safety mitigations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:39:57+00:00'
  source_content_hash: ddc0c2a8daf91a6c336aa844e699386025bfca5dedebeba9c990af56d7b5846f
  reading_scope: full_text
---

# Sora 系统卡：视频生成模型的能力与安全缓解措施

博客介绍 Sora 是 OpenAI 的视频生成模型，支持文本、图像和视频输入，可生成最高 1080p、最长 20 秒的视频，采用扩散模型加 transformer 架构，并沿用 DALL·E 3 的重描述（recaptioning）技术提高文本遵循度。系统卡详述了安全措施：训练前数据过滤、多模态审核分类器、自定义 LLM 过滤、输出分类器与屏蔽词表；外部红队从 2024 年 9 月至 12 月在九个国家测试了超过 15000 次生成，发现医疗情境或科幻设定提示词曾削弱对色情内容的安全防护。针对未成年人内容，博客报告了一个近 5000 张图像评测数据集上的 18 岁以下人物分类器，整体精确率 80.95%、召回率 97.86%；裸露与暗示内容审核输入准确率 97.25%、端到端 97.59%；欺骗性选举内容过滤器召回 98.23%、精确 88.80%。来源数据包括公开数据、合作方专有数据（如 Shutterstock Pond5）及人工反馈数据。

**阅读价值：**可用于了解 AI 视频生成产品发布前如何组合数据过滤、输入输出分类器、红队测试与产品政策等分层安全措施，以及年龄限制、肖像上传分阶段开放、C2PA 元数据和可见水印等溯源手段的具体做法；文中各分类器的评测指标对设计视频内容审核系统有参考价值。

**证据与限制：**所有评测指标为 OpenAI 自报结果，基于约 200 或约 500 个样本的内部评测集，不代表真实使用环境下的表现。官方承认分类器可能误报成年人或非写实儿童图像，且年龄预测模型可能存在种族偏差。欺骗性选举内容评测基于合成数据提示词。18 岁以下人物上传在试点期间不允许，肖像上传功能仅向部分用户开放。

[原文](https://openai.com/index/sora-system-card)
