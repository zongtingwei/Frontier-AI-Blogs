---
article_id: 5cda8fddacd5c5caa58c
source_content_hash: 8615e1386d32d7dc024d7b90e04fafcf56faaee600e70f21530aa8992e08b191
generated_at: '2026-12-13T12:36:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8615e1386d32d7dc024d
source_anchor: we developed an agent that can efficiently identify bugs in large software
  projects
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:31+00:00'
  source_content_hash: 8615e1386d32d7dc024d7b90e04fafcf56faaee600e70f21530aa8992e08b191
  reading_scope: full_text
---

# 用 Claude 与属性测试在 Python 生态中自动找 bug

博客介绍一个基于 Claude Code 的 agent，通过阅读类型标注、docstring、函数名和注释推断代码应满足的一般性质，并用 Hypothesis 写属性测试来发现 bug。在 100 多个热门 PyPI 包上运行，984 份报告中人工抽检 50 份，56% 为有效 bug，32% 值得上报；按 15 分制评分排序后，最高分报告中 86% 有效、81% 可上报。已在 NumPy、aws-lambda-powertools、tokenizers 等库报告多个 bug，部分补丁已被合并。

**阅读价值：**可用于了解如何让 LLM 自动生成属性测试来发现开源库逻辑 bug，其五步 agent 流程（读代码、提性质、写测试、自反思、出报告）和降低误报的审核方法可直接借鉴到自己的测试工具链中。

**证据与限制：**56%/32%/86% 等数字基于小规模人工抽检，非全量验证；python-dateutil 案例显示对语义微妙的代码 agent 可能误判性质；作者指出该工作针对一般 bug 而非安全漏洞，自动生成补丁属未来方向。

[原文](https://www.anthropic.com/research/property-based-testing)
