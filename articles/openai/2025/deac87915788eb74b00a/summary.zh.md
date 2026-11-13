---
article_id: deac87915788eb74b00a
source_content_hash: 16309f1bdaab43e84f851d49d6bbebef8d4fdb70fd6247b394a85cca0b32a6b8
generated_at: '2026-11-13T07:22:18+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: dc6ea522bac052
source_anchor: Finance experts review the structured output, complete with annotations
  and references for any non-standard terms.
validation: schema, Chinese text, exact source anchor, source version
---

# OpenAI 如何将合同转化为可检索数据

文章介绍 OpenAI 内部合同数据智能体，将 PDF、扫描件和带手写修改的照片统一接入，再通过检索增强提示提取结构化条款。系统为非标准条款提供解释与引用，财务专家负责复核并确认 ASC 606 分类，输出进入数据仓库供查询分析。官方报告审查耗时减半、数据可隔夜准备，并称这一架构已支持采购、合规和月末结账等流程。

**阅读价值：**为合同处理提供可参考的实施路径：统一输入、按需检索、附证据提取、人工判断和结构化入库，重点减少重复录入。

**证据与限制：**这是仅在 OpenAI 内部使用的案例；效率提升属于企业自报，未给出样本范围、测量方法或提取准确率，不能据此认定系统可独立完成会计判断。

[原文](https://openai.com/index/openai-contract-data-agent)
