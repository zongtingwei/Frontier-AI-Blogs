---
article_id: 1dbe22633003a2af4fdd
source_content_hash: 85c73390ae27975b25a1ee84b46573ffe40ee61d6e0325829381b526a5fbed57
generated_at: '2026-12-23T01:39:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 85c73390ae27975b25a1
source_anchor: tests that require byte-for-byte parity on observable outputs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:25+00:00'
  source_content_hash: 85c73390ae27975b25a1ee84b46573ffe40ee61d6e0325829381b526a5fbed57
  reading_scope: full_text
---

# 提升 COBOL、Fortran 等低资源编程语言的编码能力

博客介绍 OpenAI 最新模型在 COBOL、Fortran、Visual Basic 等低资源语言上的编码改进。新基准 MultiLangBench 要求模型从零构建兼容 SQLite 的数据库引擎，覆盖 20 种语言；GPT-6 Astra 平均测试通过率 87.4%，GPT-6 Luna 为 40.3%（估算 API 成本低约 78%）。另一项 COBOL 迁移评测要求迁移到 C++、Java、Kotlin、Python 或 Rust 并保持行为一致，GPT-6.1 Sol 低推理力度下准确率 86.6%，高推理力度达 97.9%。

**阅读价值：**MultiLangBench 评测设置与测试套件已在 GitHub 发布，开发者可按自己使用的语言查看各语言成绩与缺口；维护遗留系统的团队可参考 COBOL 迁移评测中行为保持（如定点运算不舍入）的具体设计。

**证据与限制：**结果均来自 OpenAI 自建评测，迁移成功仅指隐藏测试的字节级输出一致，博客明确指出用于生产软件仍需专家审查并对照系统业务规则和依赖进行测试；文中数据为官方报告，非第三方验证。

[原文](https://openai.com/index/low-resource-programming-languages)
