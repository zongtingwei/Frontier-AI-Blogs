---
article_id: e68246067eeddf6e1d69
source_content_hash: b868c175077e927c9baa096a38cd3362855c1ca8df509c84698d1d0356db5447
generated_at: '2026-11-16T06:30:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b868c175077e927c9baa
source_anchor: Future Claude models will generate text that contains a watermark.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:30:35+00:00'
  source_content_hash: b868c175077e927c9baa096a38cd3362855c1ca8df509c84698d1d0356db5447
  reading_scope: full_text
---

# Claude 文本水印工作原理说明

博客介绍未来 Claude 模型生成的文本将包含水印，用于判断 Claude 参与写作的可能性，以符合欧盟 AI 法案。方法基于 Google DeepMind 2024 年在 Nature 发表的 SynthID-Text：只在多个候选词同等合理时改变随机性来源，用密钥生成可检测的模式。博客说明水印不影响输出质量与价格、不含用户身份信息、代码和事实性段落水印较弱，并推出面向监管者、媒体、研究者等合格组织的检测 API 私有预览。

**阅读价值：**帮助用户了解水印如何嵌入文本、哪些文本类型水印较稀疏（事实陈述、校对、代码），以及检测 API 的准入范围和绕过水印的限制（完全重写可移除）。

**证据与限制：**博客介绍为 Anthropic 自述方案，效果与质量影响引用官方内部测试及 Google DeepMind 论文结果；水印只能估计 Claude 参与的可能性，不能确认人类写作或区分其他 AI，小样本检测可靠性低。检测 API 发布时仅限欧盟法规要求的合格组织。

[原文](https://www.anthropic.com/news/claude-text-watermark)
