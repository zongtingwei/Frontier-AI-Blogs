---
article_id: aeba4a5ac745f0d1771c
source_content_hash: d69ee2a7e23c80fb4e387d5ef9f2de91ee2d9a5914fbc51604a71d9d7bfc94f2
generated_at: '2026-12-14T12:40:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d69ee2a7e23c80fb4e38
source_anchor: Real overeager actions (n = 52). Curated from sessions where an employee
  denied the action
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:40:35+00:00'
  source_content_hash: d69ee2a7e23c80fb4e387d5ef9f2de91ee2d9a5914fbc51604a71d9d7bfc94f2
  reading_scope: full_text
---

# Claude Code auto mode 构建解析：用分类器替代逐条权限审批

博客介绍 Claude Code 的 auto mode：输入层用提示注入探针扫描工具输出，输出层用运行在 Sonnet 4.6 上的两阶段 transcript classifier（先单 token 快筛，再按需推理）审批 shell、网络请求等有风险操作，项目内文件编辑等低风险操作直接放行。在 10,000 条真实内部流量上端到端误报率 0.4%，在 52 个真实过度主动行为上漏报率 17%，在 1,000 条合成数据外泄任务上另行测试召回；误报通过重试机制恢复，连续 3 次或累计 20 次拦截则升级人工。分类器仅见用户消息与工具调用，剥离助手文本与工具输出以增强注入鲁棒性。

**阅读价值：**适合评估或搭建 agent 自动审批机制时参考：其分层放行设计、可定制的环境/拦截/例外三类配置槽位、以及两阶段分类的成本-召回权衡思路可直接借鉴；17% 漏报的具体失败模式（识别了危险但误判用户授权范围）也为威胁建模提供实例。

**证据与限制：**评测基于 Anthropic 内部流量与自建数据集，其中真实过度主动行为样本仅 52 条；博客自报性能数据未含外部独立验证。博客明确指出 auto mode 不是高风险基础设施下细致人工审批的替代品，残留风险仍需用户自行判断。

[原文](https://www.anthropic.com/research/claude-code-auto-mode)
