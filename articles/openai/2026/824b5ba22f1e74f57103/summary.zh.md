---
article_id: 824b5ba22f1e74f57103
source_content_hash: 225c81dea89fbaff7b03e937f0db55dfe446fecc3cfdbaffdabf73cfa67a09c7
generated_at: '2026-12-23T01:39:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 225c81dea89fbaff7b03
source_anchor: eight agent-assisted scientific computing projects primarily in the
  life sciences
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:28+00:00'
  source_content_hash: 225c81dea89fbaff7b03e937f0db55dfe446fecc3cfdbaffdabf73cfa67a09c7
  reading_scope: full_text
---

# OpenAI 智能体时代科学计算实地报告：八个案例的经验与局限

OpenAI 发布一份探索性实地报告，汇集八个由智能体辅助的科学计算项目案例，主要面向生命科学，其中五个仅使用 Codex，三个结合使用 Codex 和 Claude Code，范围涵盖日常维护、定向优化、大规模语言迁移和 GPU 原生重设计。报告总结出反复出现的主题：智能体能高效处理范围明确的任务，但无法可靠判断结果是否科学有效，常在有明显错误时仍表达自信，因此需要借助外部参照或可测量验收目标来验证。项目普遍采用分阶段、反馈驱动的迭代方式完成，实现收尾的“最后一公里”往往最费时。

**阅读价值：**读者可了解用编码智能体现代化科学软件的具体工作模式：把大目标拆成小改动、用中间基准和测试系统评估智能体产出，以及以输出一致、与现有工具对齐、统计行为合理或预设模拟数据答案等可验证标准衡量正确性；对规划类似迁移或重写项目有直接参考价值。

**证据与限制：**报告自述为回顾性、探索性，案例由各项目团队撰写，属团队自报经验而非对照评测；八个案例主要集中于生命科学，结论不一定推广到其他领域。报告同时指出并行重写易导致用户碎片化，且明确说明不能仅靠翻译源码复制成熟软件中的未成文约定、兼容性要求与用户信任。

[原文](https://openai.com/index/scientific-computing-agentic-ai)
