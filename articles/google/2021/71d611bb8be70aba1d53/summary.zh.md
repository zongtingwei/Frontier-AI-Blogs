---
article_id: 71d611bb8be70aba1d53
source_content_hash: 72fe44deeefcbb51aadaf906c01fd2c2355e3c82b648cda19440e31895fabaaf
generated_at: '2026-11-16T11:12:25+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 72fe44deeefcbb51aada
source_anchor: language modeling improves continuously as we increase the size of
  the
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:25+00:00'
  source_content_hash: 72fe44deeefcbb51aadaf906c01fd2c2355e3c82b648cda19440e31895fabaaf
  reading_scope: full_text
---

# RETRO：通过从数万亿 token 检索改进语言模型

RETRO 为 Transformer 增加文本检索数据库，覆盖网页、书籍、新闻和代码；最近邻搜索返回相似片段及其后续，模型结合文档级自注意力与片段级交叉注意力预测续文。检索库扩大至2万亿 token 时，语言建模表现持续改善。Pile 实验中，75亿参数 RETRO 在16个数据集中的10个胜过1750亿参数 Jurassic-1，并在9个胜过2800亿参数 Gopher。

**阅读价值：**展示以检索替代单纯扩大参数的路线，可用于研究模型效率、事实性续写、预测可解释性，以及通过修改检索库直接干预输出。

**证据与限制：**结果来自所述 Pile 基准和样例，并非所有数据集均领先，也不能保证生成内容始终真实、切题或安全；安全干预仅被描述为可行途径。

[原文](https://deepmind.google/blog/improving-language-models-by-retrieving-from-trillions-of-tokens)
