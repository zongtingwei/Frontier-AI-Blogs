---
article_id: 30f48121decc708b123e
source_content_hash: 3d426e600d4f35d2f194570a4111025abd299ce430cb71c43b5cdb1a41390c69
generated_at: '2026-12-19T06:31:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3d426e600d4f35d2f194
source_anchor: 'limited preview of the GPT‑5.6 series: Sol, our flagship model'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:31:28+00:00'
  source_content_hash: 3d426e600d4f35d2f194570a4111025abd299ce430cb71c43b5cdb1a41390c69
  reading_scope: full_text
---

# GPT‑5.6 系列预览：Sol、Terra 与 Luna 及分层安全防护

官方博客介绍GPT‑5.6系列预览：旗舰模型Sol、均衡模型Terra（比GPT‑5.5便宜2倍）与低成本模型Luna，预览阶段仅向少量可信合作伙伴开放API和Codex。Sol引入max推理档位和基于子代理的ultra模式，在Terminal‑Bench 2.1、GeneBench v1、ExploitBench和ExploitGym等评测上有提升，但未达到Preparedness Framework的Cyber Critical阈值。博客还说明分层防护栈（模型训练约束、实时分类器、账户级审查）、超过70万A100等效GPU小时的自动化红队测试，以及定价（Sol为$5/$30每百万token等）和Cerebras上最高750 tokens/秒的部署计划。

**阅读价值：**了解GPT‑5.6三个档位的定位、定价与缓存计费规则，以及当前预览阶段的访问范围和限制；对关注安全评测与防护机制（分层拦截、自动化红队、专家红队）的开发者可了解各层防护的具体运作方式和预览期可能遇到的拦截与延迟。

**证据与限制：**评测结果来自OpenAI自报的基准测试，部分延迟与成本由离线模拟估算，真实表现可能差异较大；官方明确说明基准阈值无法覆盖所有使用场景，预览阶段防护可能误拦合法的双用途安全工作；广泛可用时间未确定，官方报告的防护效果预期尚需预览期检验。

[原文](https://openai.com/index/previewing-gpt-5-6-sol)
