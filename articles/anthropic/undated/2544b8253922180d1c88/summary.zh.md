---
article_id: 2544b8253922180d1c88
source_content_hash: 5bfb5a32bf04a65306bfd1b56aef4b704e1e982f65623bade3d7ec6b03db0d30
generated_at: '2026-11-13T08:14:42+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: aafc8996cf1c0f
source_anchor: These examples are a warning that feature visualizations may be unhelpful
  or actively mislead
validation: schema, Chinese text, exact source anchor, source version
---

# 电路研究进展：2025年4月

这篇更新通过归因图分析 Haiku 的一次失败越狱，发现模型也会拒绝采用相似拼写形式的无害检测问题；干预实验支持拒绝开头与主题共同推动后续错误措辞的解释，但未找到最初拒绝的根因。文章还展示数据分布过窄如何误导特征命名，报告十个最密集激活的 CLT 特征中六个具有看似合理的解释，并提供机制可解释性研究的技能培养建议。

**阅读价值：**为可解释性实验提供从图结构提出假说、用输入变体和干预检验的范例，并提醒研究者用多样化数据校验特征标签。

**证据与限制：**内容属于初步研究；归因图中的误差节点阻碍根因解释，训练中见过类似越狱的说法仍是猜测。密集特征的语义解释具有不确定性，CLT 的几何结论也不能直接套用于 SAE。

[原文](https://transformer-circuits.pub/2025/april-update/index.html)
