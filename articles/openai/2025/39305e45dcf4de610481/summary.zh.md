---
article_id: 39305e45dcf4de610481
source_content_hash: eb563570b60f0423a252f4781d3fa0520d5c0ae0af3f01e4666cb9a38bdc5578
generated_at: '2026-11-13T07:23:17+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: eec400ced012e9
source_anchor: standard training and evaluation procedures reward guessing over acknowledging
  uncertainty.
validation: schema, Chinese text, exact source anchor, source version
---

# 语言模型为什么会产生幻觉

文章从统计学习和评价激励解释幻觉：预训练难以仅凭语言规律推断低频任意事实，而只按正确率计分又鼓励模型在不确定时猜测。文中用 SimpleQA 展示较高正确率可能伴随更多错误，主张同时区分正确回答、错误与弃答，并修改主流评测规则，使自信错误受到更重惩罚、恰当表达不确定性获得认可。

**阅读价值：**为设计事实性评估提供参考：除正确率外，还应观察错误率和弃答率，避免将更多猜测带来的得分提升误判为可靠性提升。

**证据与限制：**这是对相关研究的博客解读，未呈现完整证明或实验细节。SimpleQA 对比属于特定评测，不能代表所有实际场景；调整评分激励是改进建议，并非已经验证能彻底消除幻觉的方案。

[原文](https://openai.com/index/why-language-models-hallucinate)
