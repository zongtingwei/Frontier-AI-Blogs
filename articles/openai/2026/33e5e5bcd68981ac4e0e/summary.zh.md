---
article_id: 33e5e5bcd68981ac4e0e
source_content_hash: a199629ffa6a32af39a904720561d6afbf08459a4b11e57c373d75f7f6943393
generated_at: '2026-11-13T07:05:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 18db2bb42b1b74
source_anchor: We found that 59.4% of the 138 problems contained material issues in
  test design
validation: schema, Chinese text, exact source anchor, source version
---

# 为何 SWE-bench Verified 已难衡量前沿编码能力

OpenAI 报告，在针对 o3 未能稳定解决的138道 SWE-bench Verified 题目开展的审计中，59.4%存在测试设计或题意问题，可能排除功能正确的解法。文章还通过诱导复现参考补丁或题目细节，发现所测三款模型均有部分训练污染迹象，因此宣布停止报告该基准成绩，暂时建议使用 SWE-bench Pro，并投入私有原创评测。

**阅读价值：**帮助读者审视编码榜单的有效性，并为基准设计提供具体检查方向：测试是否匹配题意、是否过度约束实现，以及模型是否接触过答案。

**证据与限制：**59.4%仅对应有针对性选出的困难子集，不能直接外推全部500题；污染探测覆盖指定模型与方法，SWE-bench Pro 也并非无污染。

[原文](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified)
