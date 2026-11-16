---
article_id: 43a0eb705c4154f72bc9
source_content_hash: 35d9fabcd016c3a37c91c9173482155ff0afea961ac865010e2cd3e870f75120
generated_at: '2026-11-16T11:09:59+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 35d9fabcd016c3a37c91
source_anchor: 经过上百名专业设计师GSB盲测对比上一代模型胜率综合提升30%以上
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:59+00:00'
  source_content_hash: 35d9fabcd016c3a37c91c9173482155ff0afea961ac865010e2cd3e870f75120
  reading_scope: full_text
---

# Hy Image3.5 preview 发布：文本渲染、真实感与编辑一致性提升的图像生成模型

腾讯发布 Hy Image3.5 preview，支持文生图与图生图，单次最多上传 5 张参考图，支持多轮创作、连续编辑、多种尺寸比例及最高 2K 分辨率输出。官方称在文本渲染与布局、真实感与风格表现力、编辑一致性方面较上一代提升，经过上百名专业设计师 GSB 盲测，对上一代胜率综合提升 30% 以上。模型通过与元宝、WorkRally、Miora、WorkBuddy、ima 等产品 Co-design 迭代，ima 相关生图调用量达上线初期 3 倍。

**阅读价值：**可作为评估专业视觉生产（海报、知识卡片、信息图、UI、影视资产、批量创作）时选用模型的参考；定价信息具体：腾讯云 API 中国输入免费、输出（2K 分辨率及以下）0.15 元/张，国际输出 0.024 美元/张。官方说明采用简化架构、高效蒸馏与文本图像分支解耦部署等优化来提升推理资源利用率。

**证据与限制：**性能提升数据（GSB 盲测胜率、调用量增长）均为官方自报，未公开盲测细节与样本构成；效果示例为官方选定的提示词与输出；产品为 preview 阶段，正式版仍在迭代中，实际效果需自行验证。

[原文](https://hunyuan.tencent.com/hy-image35-preview)
