---
article_id: a0503459ef4eb642b64e
source_content_hash: 2ced90b4cd31054605e62871f2b6c57813b312942f70774bc1c1fee8dd564900
generated_at: '2026-11-13T07:13:23+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: aace1012931979
source_anchor: SDF’s success is not universal, as implausible facts that contradict
  basic world knowledge are brittle
validation: schema, Chinese text, exact source anchor, source version
---

# 信不信由你：大语言模型对植入事实的信念有多深

研究以泛化使用、面对质疑的稳健性和内部表征三个维度衡量“信念深度”，比较提示、局部权重编辑与合成文档微调（SDF）。实验发现提示可让植入事实用于间接任务，却容易在质疑下失效，局部编辑则难以形成连贯泛化；SDF 更常产生持久且可泛化的行为变化，但明显违背基础知识的事实仍脆弱，并可被内部探针区分。

**阅读价值：**为评估知识编辑是否超越直接问答记忆提供研究框架，可参考其下游任务、对抗挑战和内部探针组合设计验证流程。

**证据与限制：**研究中的“信念”是功能性操作定义，主要测试简单事实，不涵盖复杂知识体系或价值偏好；对抗探针仍能区分多数植入事实，SDF 仅部分成功。

[原文](https://alignment.anthropic.com/2025/believe-it-or-not)
