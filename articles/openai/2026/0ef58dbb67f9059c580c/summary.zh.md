---
article_id: 0ef58dbb67f9059c580c
source_content_hash: 6201bee0af6579f1a4243550d5e9e36745a1ed00e524631d3bd87db1f5152dc1
generated_at: '2026-11-13T06:59:04+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c57098481c57ff
source_anchor: For lightweight classification and fast responses, Uber uses faster,
  nano/mini models.
validation: schema, Chinese text, exact source anchor, source version
---

# Uber 利用 OpenAI 构建司机助手与语音叫车体验

文章介绍 Uber 如何利用 OpenAI 模型，将收入趋势、热力图等市场信息转化为司机可追问的建议，并以多智能体架构按任务复杂度分配模型，由内部 AI Guard 筛查输入输出。乘客端的语音体验结合 Realtime API、已存地点及用户上下文，理解完整出行需求并同步语音与界面反馈。当时 Uber Assistant 正在美国司机网络中实验性推广，覆盖数十万司机的测试体验，语音叫车则计划在随后数周推出。

**阅读价值：**为实时服务产品提供模型分层路由、治理层与语音交互的设计参考，也展示如何把复杂业务数据转成用户可理解的行动建议。

**证据与限制：**司机上手、重复使用及时间利用改善主要来自企业陈述，未给出对照实验或收入增幅；测试覆盖不等于全面可用，语音叫车当时仍处于推出阶段。

[原文](https://openai.com/index/uber)
