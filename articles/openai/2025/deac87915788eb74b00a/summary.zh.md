---
article_id: deac87915788eb74b00a
source_content_hash: d7aa2e18d6f84f22233da1a4a65cc8d78d210f2b8157af6edda10503fb94eac9
generated_at: '2026-12-18T02:46:49+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d7aa2e18d6f84f22233d
source_anchor: the team went from reviewing hundreds of contracts each month to more
  than a thousand
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:46:49+00:00'
  source_content_hash: d7aa2e18d6f84f22233da1a4a65cc8d78d210f2b8157af6edda10503fb94eac9
  reading_scope: full_text
---

# OpenAI 用合同数据 Agent 将合同转为可检索的结构化数据

博客介绍 OpenAI 内部财务与工程团队构建的合同数据 Agent，用于处理逐月从数百份增至一千多份的合同。流程分三步：摄取 PDF、扫描件乃至手机拍照等文件；用检索增强的提示推理解析出结构化数据并标注非标准条款；再由财务专家复核并确认 ASC 606 分类。官方报告称审核时间缩短一半、结果隔夜就绪，且无需随合同量同步扩充人手。

**阅读价值：**展示了将 AI 文档解析用于财务合同管理的具体流程设计：结构化输出、引用标注、专家复核环节，可作为处理类似大批量文档业务的参考。

**证据与限制：**此为 OpenAI 内部使用案例，效果数据（如审核减半、容量达数千份）来自官方自报，未披露独立验证；文中未给出具体模型版本与技术实现细节。

[原文](https://openai.com/index/openai-contract-data-agent)
