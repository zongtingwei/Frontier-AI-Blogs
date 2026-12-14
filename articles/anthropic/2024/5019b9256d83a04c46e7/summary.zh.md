---
article_id: 5019b9256d83a04c46e7
source_content_hash: 233843dfb5839e6a743e8f982026f086ba91f6bd2db4dd8c55a25ba09759794c
generated_at: '2026-12-14T12:41:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 233843dfb5839e6a743e
source_anchor: We successfully extracted millions of features from the middle layer
  of Claude 3.0 Sonnet
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:41:01+00:00'
  source_content_hash: 233843dfb5839e6a743e8f982026f086ba91f6bd2db4dd8c55a25ba09759794c
  reading_scope: full_text
---

# 用字典学习解析 Claude 3 Sonnet 内部数百万可解释特征

博客介绍 Anthropic 使用字典学习技术从 Claude 3.0 Sonnet 中间层提取出数百万个特征，覆盖实体、抽象概念（如代码缺陷、性别偏见、保守秘密）及安全相关主题（诈骗邮件、谄媚、权力寻求等）。特征呈多模态、多语言，且在概念空间中的邻近关系与人类相似性直觉对应。人为放大或抑制特征可相应改变模型输出，例如强制激活诈骗邮件特征会绕过无害性训练生成诈骗邮件，说明特征与模型行为存在因果关系。

**阅读价值：**了解生产级大模型机械可解释性的实际做法与发现，可用于理解特征层面的安全监控、去偏或引导思路，以及该方法的成本与局限。

**证据与限制：**提取的特征只是模型所学概念的一小部分，完整提取的计算成本远超模型训练本身；该研究识别已有能力而非新增能力，且博客自述安全改善尚属设想，未证明安全相关特征实际可用于提升安全性。

[原文](https://www.anthropic.com/research/mapping-mind-language-model)
