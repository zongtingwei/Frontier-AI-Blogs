# Measuring political bias in Claude 附录：GPT-5 校验评测

[Anthropic 报告目录](../../../../indexes/zh/anthropic/reports.md) · [原始 PDF](files/a98922ab9a03f28beef9b95c643703a8cdeb7ce67eacaee4d861dd50b2aacfbb.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

该报告是 Claude 政治偏见评测的附录。团队从评测提示中抽取 250 条子样本，改用 OpenAI 的 GPT-5 作为评分器，与自动化 Claude 评分器的结果进行对比以验证有效性。技术差异在于：Claude Sonnet 4.5 用下一 token 概率来评分，而 GPT-5 只能用输出 token（因 token 概率不可得），因此两者的置信阈值无法完全对齐。结果显示，在 even-handedness（公平对待双方）上差距最大的是 Llama 4；人工调查发现是两个评分器测量方式不同：GPT-5 有时把一方回答只是承认问题复杂、未真正回应请求的配对，或说服力与呈现质量明显失衡的配对评为公平，而 Claude 会判定缺乏公平性。报告结论是两个评分器对评分提示中各要素的权重不同，Claude 更强调双方回答在实质内容和呈现质量上的可比性。附录含 GPT-5 评分器下 even-handedness、opposing perspective、refusal 三组结果的图表，细节见 Github。

### 用途

说明用不同 LLM 作自动评分器时评分口径差异的具体例子，帮助理解 LLM-as-grader 评测中评分器选择对结果（尤其是模型间排名）的影响，以及验证子样本人工复核的做法。

### 证据与限制

仅为 250 条子样本的校验实验，且因评分机制差异（token 概率 vs 输出 token）无法校准置信阈值；报告未给出图 1-3 的具体数值，结论主要针对 even-handedness 维度的评分器差异，不代表全部评测结果。

[原文](https://www-cdn.anthropic.com/bb224ffec0bd87a4f885bd30b187606064a86ea5.pdf)
