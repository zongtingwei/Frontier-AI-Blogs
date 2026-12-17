---
article_id: d2b5b29b4c8155256199
source_content_hash: f449de6bbe01a8777f6fe88d02766dedf67b5c94bbaf9177152d807181fe0275
generated_at: '2026-12-17T05:39:13+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f449de6bbe01a8777f6f
source_anchor: Text watermarking and detection remain early technologies with significant
  limitations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:39:12+00:00'
  source_content_hash: f449de6bbe01a8777f6fe88d02766dedf67b5c94bbaf9177152d807181fe0275
  reading_scope: full_text
---

# OpenAI 应对欧盟文本溯源规则：textGrain 水印方案与限制说明

博客介绍 OpenAI 为响应欧盟 AI 法案推出的文本水印方案 textGrain：在模型选词中加入不可见统计信号，检测器据此判断文本是否含 OpenAI 水印。官方评测显示，在目标误报率 1% 时，200 词元段落检出率约 80%，400 词元约 95%，数学类文本更低；替换 10% 同义词使检出率从约 92% 降至 66%，替换 25% 降至 17%。在 Astra 模型基准上，加水印与不加水印成绩差异不大。

**阅读价值：**可用于了解文本水印的实际检出条件（长度、题材、改写影响）、水印信号不能说明什么（人类贡献、所有权、用户身份、准确性），以及欧盟内 ChatGPT/Codex 与 API 选择加入的具体安排；技术论文与代码已公开。

**证据与限制：**检测率为官方自报评测结果（基于 ELI5 数据集），理想条件下的表现不保证日常使用可靠；水印不验证内容真伪，未检出也不证明人写；检测器初期仅向获批研究人员开放。

[原文](https://openai.com/index/eu-text-provenance)
