---
article_id: ddac8850e482fa2be8c1
source_content_hash: bb8d5764d3242004eee2858c180f43b46daa69bd2d130973d7bb18a0dbaebbad
generated_at: '2026-12-18T02:47:04+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bb8d5764d3242004eee2
source_anchor: our classifier correctly identifies 26% of AI-written text
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:03+00:00'
  source_content_hash: bb8d5764d3242004eee2858c180f43b46daa69bd2d130973d7bb18a0dbaebbad
  reading_scope: full_text
---

# OpenAI 发布区分 AI 生成文本的分类器

博客介绍 OpenAI 训练了一个用于区分人类与 AI 所写文本的分类器，方法是在同主题的人类文本与多家机构 AI 文本配对数据集上微调语言模型。官方评测显示其在英文挑战集上仅正确识别 26% 的 AI 文本，同时有 9% 的人类文本被误判为 AI 所写；可靠性随文本变长而提升。官方明确说明该工具不应作为主要判断依据，且于 2023 年 7 月 20 日因准确率低而停止提供。

**阅读价值：**帮助读者理解 AI 文本检测工具当时的实际准确率与误判率，以及短文本、非英语文本和代码等具体失效场景，可作为评估此类检测工具局限的参考案例。

**证据与限制：**该分类器当时对短于 1,000 字符的文本极不可靠，仅建议用于英文文本，人类文本可能被高置信度误判，且 AI 文本可经编辑规避检测；该工具已于 2023 年 7 月 20 日因准确率低而下线，不能视为当前可用产品。

[原文](https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text)
