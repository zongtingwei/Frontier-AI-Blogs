---
article_id: 441c60b2d154befcfa01
source_content_hash: daa2a5f8ad0f6fac503de3c638b5785fdd0fb71bd459e7324b3fda58181cf273
generated_at: '2026-12-13T12:36:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: daa2a5f8ad0f6fac503d
source_anchor: The description determines when your skill activates, making it the
  most critical component.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:51+00:00'
  source_content_hash: daa2a5f8ad0f6fac503de3c638b5785fdd0fb71bd459e7324b3fda58181cf273
  reading_scope: full_text
---

# 如何创建 Claude Skills：步骤、限制与示例

博客介绍如何为 Claude 编写 SKILL.md 技能文件：先明确任务目标，再写名称、描述和指令三要素，其中名称与描述是唯一影响触发判断的部分。文章给出上传到 Claude.ai、Claude Code 和开发者平台的方法，提出覆盖正常、边界与超范围请求的测试矩阵，并以 docx 文档处理、品牌规范、前端设计三个技能示例说明优秀写法。

**阅读价值：**可按文中五步法和测试矩阵为特定工作流编写可靠的 Claude 技能；示例中强弱描述对比和 docx 技能的决策树、渐进式文件组织方式可直接借鉴。

**证据与限制：**属于官方操作指南，具体上传方式与功能（如计划要求、API 端点）为博客发布时表述，需以当前文档为准；触发效果依赖语义判断，文中方法不保证稳定激活。

[原文](https://claude.com/resources/articles/how-to-create-skills-key-steps-limitations-and-examples)
