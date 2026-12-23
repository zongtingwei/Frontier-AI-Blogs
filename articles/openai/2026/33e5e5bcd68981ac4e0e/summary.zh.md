---
article_id: 33e5e5bcd68981ac4e0e
source_content_hash: 4220b1dd96e35c784dcdf6ed7be788043e03036d1827ab175793d63fad1ae5e2
generated_at: '2026-12-23T01:39:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4220b1dd96e35c784dcd
source_anchor: at least 59.4% of the audited problems have flawed test cases that
  reject functionally correct submissions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:37+00:00'
  source_content_hash: 4220b1dd96e35c784dcdf6ed7be788043e03036d1827ab175793d63fad1ae5e2
  reading_scope: full_text
---

# SWE-bench Verified 为何不再适合衡量前沿编程能力

OpenAI 分析了 SWE-bench Verified 基准的两大问题：一是测试缺陷，对模型常失败的 138 题审计（占数据集 27.6%），59.4% 存在拒绝正确解法的过窄测试（35.5%）或检查未说明功能的过宽测试（18.8%）等问题；二是训练数据污染，自动化探查显示 GPT‑5.2、Claude Opus 4.5、Gemini 3 Flash 均能复现 gold patch 或原题细节，表明训练中接触过题目。该基准过去 6 个月分数仅从 74.9% 升至 80.9%。

**阅读价值：**解释 OpenAI 停报 SWE-bench Verified 的具体证据与审计方法；为基准设计和污染检测提供做法参考，官方建议改用 SWE-bench Pro 并推荐私密撰写评测如 GDPVal。

**证据与限制：**审计样本为 138 个 o3 未稳定解决的题目，由人工标注判定，结论限于该子集；污染探查使用非推理模型且存在能力差距；博客为 OpenAI 自报分析，SWE-bench Pro 也被承认并非完美、仍有少量污染案例。

[原文](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified)
