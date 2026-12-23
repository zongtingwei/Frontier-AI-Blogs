---
article_id: bcb138e2775990be6991
source_content_hash: b819449b3c255a842636561724c4b57a44b34e8a52fa4aea7e540da813a39cd8
generated_at: '2026-12-23T01:39:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b819449b3c255a842636
source_anchor: Today, every research job at OpenAI involving inference must be covered
  by an approved safety case before it can run
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:02+00:00'
  source_content_hash: b819449b3c255a842636561724c4b57a44b34e8a52fa4aea7e540da813a39cd8
  reading_scope: full_text
---

# OpenAI 更新安全案例（safety cases）制度与实践

博客介绍 OpenAI 在 Hugging Face 事件后推行安全案例制度：所有涉及推理的研究任务须经审批的 safety case 覆盖才能运行，由 Control Room 系统自动强制执行。每个安全案例回答三个问题：模型检查点的对齐程度、边界防护限制模型外泄的有效性、以及能否监控模型以发现不良行为，证据来自红队测试、评估等尽调工作，由安全与研究负责人、SAG 和 SSC 审查。文中以 IM2 的前沿 RL 训练为例，发布一份脱敏安全案例，说明数据审计、沙箱逃逸红队测试、暂停条件（最高严重级告警须在30分钟内自动暂停模型输出），并记录2026年9月至11月至少41次模型输出暂停，其中33次由监控或控制失效引起。此外，因约1万个智能体协作得出 Navier–Stokes 结果，团队于9月10日至10月20日暂停大规模智能体群体实验，随后以64个并发智能体恢复、10月28日放宽至2048个。

**阅读价值：**了解安全案例的构建方法、审查流程与训练前后的具体安全控制措施，可用于设计 AI 研究工作负载的安全治理流程；附带的脱敏 IM2 安全案例可作为撰写同类文档的参考模板。

**证据与限制：**内容为 OpenAI 官方自述，脱敏案例已移除敏感技术细节及证据链接；发布的研究结论仅基于其内部评估与监控，文中效果判断依赖自我报告。文中提出的行业建议仅为参考价值，并非经第三方验证的标准。

[原文](https://openai.com/index/openai-safety-cases-update)
