---
article_id: 3f0ad9885655771c22ca
source_content_hash: 0f913111865c13a56b7289358d95bdbfb85662ba6f04138b78e31038633155b2
generated_at: '2026-11-13T15:42:21+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 0f913111865c13a56b72
source_anchor: Rejection sampling provides a substantial benefit, with the 175B best-of-64
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:42:21+00:00'
  source_content_hash: 0f913111865c13a56b7289358d95bdbfb85662ba6f04138b78e31038633155b2
---

# WebGPT：结合网页浏览与人类反馈的长篇问答研究报告

报告研究如何微调 GPT-3，使其在文本浏览环境中调用 Bing 搜索、访问网页并摘录证据，再依据收集的引用生成长篇回答；研究收集约六千次人工示范和两万一千五百次答案比较，以 ELI5 问题为主，分别用于行为克隆、偏好奖励建模，并比较带 KL 惩罚的 PPO 强化学习与按奖励择优的拒绝采样。最佳配置为一千七百五十亿参数模型经行为克隆后从六十四个候选答案中择优，在 ELI5 测试中，相对人工示范答案和 Reddit 最高票答案的人工偏好率分别为56%和69%，平局按半次偏好计入，后一比较移除了模型引用；拒绝采样相对行为克隆基线的偏好率为68%，强化学习为58%，两者结合未显示明显额外收益。在 TruthfulQA 上，最佳模型回答的真实率为75%，同时真实且有信息量的比例为54%，超过基础 GPT-3 但仍低于人类；报告同时指出，模型仍会采用不可靠来源、错误转述证据或顺从问题中的错误前提，引用也可能增加用户对答案的过度信任。

**阅读价值：**为研究带引用的检索问答提供可参考的浏览环境、人工比较流程及训练方案，尤其适合分析奖励择优采样与强化学习在推理算力和答案质量之间的取舍；附录还交代了数据划分、超参数和比较数据集结构。

**证据与限制：**结果主要来自 ELI5 分布与指定标注标准下的模型评测，人工偏好率不等于客观事实正确率，引用支持度也不等于独立事实核查。Reddit 对照存在风格及回答意图差异；TruthfulQA 将答案截至50个 token 并删除残句，约3%的答案因此为空且被计为真实但无信息量。部分扩展实验采用奖励模型代理评分，报告未直接验证其减少细微幻觉的假设。

[原文](https://arxiv.org/pdf/2112.09332)
