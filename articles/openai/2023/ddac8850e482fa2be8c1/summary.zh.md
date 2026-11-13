---
article_id: ddac8850e482fa2be8c1
source_content_hash: 265b0a1f7d7aba8f3800d125502be6a7f3ca31569b7134bf2d77d163b65dd943
generated_at: '2026-11-13T07:45:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: faec2119e898da
source_anchor: We’ve trained a classifier to distinguish between text written by a
  human and text written by AIs
validation: schema, Chinese text, exact source anchor, source version
---

# 用于识别 AI 生成文本的分类器

文章介绍一个通过同主题人类与 AI 文本配对数据微调的检测分类器，原意是辅助识别冒充人类创作的内容。官方报告，在英语挑战集上，它仅将 26% 的 AI 文本正确标为“可能由 AI 撰写”，同时误标 9% 的人类文本。页面更新注明该工具已于 2023 年 7 月 20 日因准确性不足停用，并强调此类判断不应作为主要决策依据。

**阅读价值：**适合用作文本来源检测的局限案例，帮助教育和内容审核场景区分检出率、误报率与可接受的证据强度。

**证据与限制：**短于 1,000 字符的文本尤其不可靠，其他语言、代码和分布外输入表现较差；编辑可规避检测，模型也可能自信误判人类作品。

[原文](https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text)
