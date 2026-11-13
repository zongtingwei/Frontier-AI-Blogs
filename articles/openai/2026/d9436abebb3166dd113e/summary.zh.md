---
article_id: d9436abebb3166dd113e
source_content_hash: 817f60ea00a8b9427d06e120479ca0ea3b4f12866aa5296ef3c9c88c1e59e370
generated_at: '2026-11-13T14:57:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 817f60ea00a8b9427d06
source_anchor: the first Instant model that we are treating as High capability in
  our Cybersecurity
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:57:03+00:00'
  source_content_hash: 817f60ea00a8b9427d06e120479ca0ea3b4f12866aa5296ef3c9c88c1e59e370
---

# GPT-5.5 Instant 系统卡：安全评测与 Preparedness 高能力认定

该系统卡（2026年5月4日，OpenAI）介绍 GPT-5.5 Instant，基准对比对象为 GPT-5.3 Instant（不存在 GPT-5.4 Instant）。报告称其为首个在生物与化学及网络安全两个 Preparedness 类别被认定为 High 能力的 Instant 模型，并相应启用生物与网络安全防护（模型级训练、自动监视器、行为方执行与安全控制）。安全评测用 Production Benchmarks（挑战性提示，not_unsafe 指标），结果显示与 GPT-5.3 Instant 大体相当，仅 gore 与 disallowed sexual content 有统计显著变动（0.703 与 0.806），后者通过系统级缓解和未成年人年龄保护补充处理；动态心理健康多轮对抗模拟评测亦大体相当。视觉输入评测表现与上一代持平。健康方面采用按回答长度调整的 HealthBench 分数：HealthBench 51.4（较上代 +1.8）、Hard 22.9（+2.7）、Professional 38.4（+5.5）、Consensus 94.7 基本持平。幻觉评测在事实性重、用户标记失败与高风险（医疗/法律/金融）提示集上较 GPT-5.3 Instant 显著改善；第一人称公平评测 harm_overall 0.0101，与此前模型差异无统计意义。能力评估：生物领域在多模态病毒学排障（350题，均超专家基线22.1%）、ProtocolQA 开放式（低于54%专家共识）、隐性知识题（含拒绝计为成功时略超80%专家基线）及 TroubleshootingBench（低于36.4%的第80百分位专家基线）上综合认定 High；网络安全在 xhigh 推理力度下评估，CTF、CVE-Bench 表现高于 GPT-5.4 Thinking，cyber range 综合通过率 76.9%（低于 GPT-5.5 Thinking 的 92.3%），且部署时使用低推理力度。AI 自我提升低于 High 门槛。

**阅读价值：**可用于了解 GPT-5.5 Instant 在内容安全、心理健康、越狱与提示注入、健康问答、幻觉、偏见及生物/网络安全能力方面的官方基线数据与防护部署方式；其长度调整的 HealthBench 计分方法（2000字符以上每500字符扣1.47至3.92分不等）也可作为评测开放式回答的参考做法。

**证据与限制：**报告自评性质：安全评测用挑战性提示集，错误率不代表生产流量平均水平；评测在基础模型上运行，未含系统级防护。HealthBench 分数随实现更新而重算，可能与此前系统卡不同。能力评测被视为能力下限，附加提示、微调或脚手架可能引出更多行为；网络安全三项基准均有局限（CTF 只测预脚本路径，CVE-Bench 仅覆盖开源 Web 应用，cyber range 缺少加固目标与真实噪声），通过三项并非判定 High 的充分条件。生物安全评测显示单独模型训练在合成困难集上仅 0.481，需依赖系统级防护达到 0.923。HealthBench 与幻觉评测不构成临床或实际效果证明。

[原文](https://deploymentsafety.openai.com/gpt-5-5-instant/gpt-5-5-instant.pdf)
