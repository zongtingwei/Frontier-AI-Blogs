---
article_id: 2bccfcbede8845ca6d35
source_content_hash: 1c2e87ac7fa883e432a2db272393a5f129d4698506c2f51412568d63634b92d2
generated_at: '2026-12-13T12:34:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1c2e87ac7fa883e432a2
source_anchor: time to a typeable page on a fresh load of claude.ai went from 3.1
  seconds to 0.55
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:07+00:00'
  source_content_hash: 1c2e87ac7fa883e432a2db272393a5f129d4698506c2f51412568d63634b92d2
  reading_scope: full_text
---

# claude.ai 两周内提速约3倍的工程实践

博客介绍团队在八月两周冲刺中让 claude.ai 与桌面端核心体验提速约3倍：聚焦四个占95%活动的用户旅程，第75百分位下首屏可输入时间从3.1秒降至0.55秒，Claude Code 会话启动从0.8秒降至0.3秒，Claude Cowork 云会话加载从2.6秒降至0.73秒（8月13日与8月27日真实用户监测对比）。团队通过单一 Slack 频道用 Claude Tag（内部研究模型，约相当于 Opus 5.5）定位瓶颈、建基准、提交三千多个改动且无一次客户可见事故；关键方法是建立可确定性量化（如 Valgrind 指令计数、React 提交数、布局偏移）的基准并以 CI "棘轮"锁定，同时靠人工把关雄心、品味与方向，高风险改动用特性旗标和渐进发布兜底。

**阅读价值：**了解如何用确定性实验室指标（指令计数、样式重算、DOM 变更、帧预算）替代噪声大的墙钟时间驱动优化，以及将 AI 代理嵌入工程流程时如何设置护栏、人工审批与渐进发布，可用于参考类似的前端性能冲刺与代理协作工作流。

**证据与限制：**数据为 Anthropic 自报的产品性能与企业内部实践，基于 p75 真实用户监测（8月13日与8月27日对比）与实验室基准，未含年份信息；提速幅度、节省用户小时数为团队估计，具体优化效果依赖其代码库与工具链，不必然可迁移。

[原文](https://claude.dev/blog/how-we-made-claude-ai-faster)
