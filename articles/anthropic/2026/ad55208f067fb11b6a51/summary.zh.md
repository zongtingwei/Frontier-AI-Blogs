---
article_id: ad55208f067fb11b6a51
source_content_hash: ff19ae09480e4c1cf838f4a582aca8b1cfda00fcc704b521680a5afdeb33e2ac
generated_at: '2026-11-16T06:30:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ff19ae09480e4c1cf838
source_anchor: has improved on a longstanding lower bound for the fraction of zeros
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:30:31+00:00'
  source_content_hash: ff19ae09480e4c1cf838f4a582aca8b1cfda00fcc704b521680a5afdeb33e2ac
  reading_scope: full_text
---

# Claude 改进黎曼ζ函数零点下界的研究记录

Anthropic 博客介绍，员工让一个未发布的研究版 Claude 尝试黎曼猜想，模型虽未解决该猜想，但在相关问题上取得进展：将ζ函数零点满足黎曼猜想的比例下界从 41.6% 提高到 67.2%。Claude 在 Claude Code 中用两个会话、约 3100 万输出 token、协调约 60 个子代理完成，结合了 Aryan、Baluyot 等人与 Bombieri 2000 年论文的研究思路，并通过数值检查、互相审稿和 arXiv 查重自检。Anthropic 数学家 Levent Alpöge 和 Ralph Furman 验证了该结果，另与 Eric Easley 合作产出通过标准验证工具的 Lean 形式化证明，专家 Brian Conrey 和 Dan Goldston 也审阅了论文。

**阅读价值：**了解 AI 模型在解析数论中组合既有研究成果的具体方法、验证流程（人工审阅加 Lean 形式化）以及用子代理协作开展数学探索的工作方式，可作为 AI 辅助数学研究的案例参考。

**证据与限制：**该结果未证明黎曼猜想本身，博客也不认为所用技术能导向证明；验证依赖 Anthropic 内部数学家和少数专家的审阅，属研究版模型在特定条件下的表现，不代表所有模型或一般数学能力。

[原文](https://www.anthropic.com/research/riemann-zeta)
