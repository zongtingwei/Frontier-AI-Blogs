# Claude 改进黎曼ζ函数零点下界的研究记录

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-10

Anthropic 博客介绍，员工让一个未发布的研究版 Claude 尝试黎曼猜想，模型虽未解决该猜想，但在相关问题上取得进展：将ζ函数零点满足黎曼猜想的比例下界从 41.6% 提高到 67.2%。Claude 在 Claude Code 中用两个会话、约 3100 万输出 token、协调约 60 个子代理完成，结合了 Aryan、Baluyot 等人与 Bombieri 2000 年论文的研究思路，并通过数值检查、互相审稿和 arXiv 查重自检。Anthropic 数学家 Levent Alpöge 和 Ralph Furman 验证了该结果，另与 Eric Easley 合作产出通过标准验证工具的 Lean 形式化证明，专家 Brian Conrey 和 Dan Goldston 也审阅了论文。

### 用途

了解 AI 模型在解析数论中组合既有研究成果的具体方法、验证流程（人工审阅加 Lean 形式化）以及用子代理协作开展数学探索的工作方式，可作为 AI 辅助数学研究的案例参考。

### 证据与限制

该结果未证明黎曼猜想本身，博客也不认为所用技术能导向证明；验证依赖 Anthropic 内部数学家和少数专家的审阅，属研究版模型在特定条件下的表现，不代表所有模型或一般数学能力。

[原文](https://www.anthropic.com/research/riemann-zeta)
