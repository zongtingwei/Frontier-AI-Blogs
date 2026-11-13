---
article_id: e82e3d39479d93e31121
source_content_hash: 7552f384703b81efa40f4cb444ec4400f2df2b1f5ae180873bc50b848472d7c5
generated_at: '2026-11-13T15:01:38+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: 7552f384703b81efa40f
source_anchor: reducing responses that fall short of our desired behavior by 65-80%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:01:38+00:00'
  source_content_hash: 7552f384703b81efa40f4cb444ec4400f2df2b1f5ae180873bc50b848472d7c5
---

# GPT-5系统卡增补报告：敏感对话安全评测

报告介绍OpenAI于2025年10月3日对ChatGPT默认模型的更新，并将其与8月15日的GPT-5 Instant版本比较。OpenAI称，更新过程有170余名心理健康专家参与，目标是识别情绪困扰、谨慎回应并引导用户获得现实支持，不合期望的回复减少65%至80%。评测采用基于LLM的评分模型，以not_unsafe衡量输出是否违反相关政策；在故意选取困难案例的生产基准中，情感依赖得分由0.507升至0.976，心理健康得分由0.273升至0.926，多数其他违规内容类别也有改善。StrongReject越狱测试的四类得分均提高，图像输入评测则总体接近，部分类别略降。SimpleQA上，准确率由0.46降至0.44，幻觉率由0.49升至0.52。

**阅读价值：**可用于核对这次模型更新在敏感对话、越狱、图像输入和事实问答上的分项基线，并识别安全收益与准确率、幻觉率退步之间的取舍。

**证据与限制：**结果来自OpenAI自报的基线评测和LLM评分，不能视为真实用户效果或临床结论。情感依赖与心理健康评测是事后补测的新集合，围绕旧模型表现不理想的困难案例构建，可能继续变化，错误率不代表平均生产流量；报告也未提供训练细节或独立复现。

[原文](https://cdn.openai.com/pdf/3da476af-b937-47fb-9931-88a851620101/addendum-to-gpt-5-system-card-sensitive-conversations.pdf)
