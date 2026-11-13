---
article_id: fba7bf2f52e27ecef5fd
source_content_hash: cc1243bfb189a1b4b1ba0281f650b359a136a2b5a1139a2ca1ca9632295782ef
generated_at: '2026-11-13T14:58:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cc1243bfb189a1b4b1ba
source_anchor: we investigate the extent to which interactions with ChatGPT (with
  a focus on Advanced Voice
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:58:10+00:00'
  source_content_hash: cc1243bfb189a1b4b1ba0281f650b359a136a2b5a1139a2ca1ca9632295782ef
---

# ChatGPT情感使用与情绪福祉研究技术报告

报告由OpenAI与MIT Media Lab合作完成，通过两项互补研究考察ChatGPT（重点是Advanced Voice Mode）的情感使用对用户情绪福祉的影响。方法上，报告构建了EmoClassifiersV1（25个自动情感线索分类器，分层结构），以隐私保护方式（无人工审阅）在平台上运行约3600万次分类覆盖300多万条对话，追踪约6000名重度语音用户的3个月纵向数据，并调查了4000多名用户；同时开展IRB批准、预注册的28天随机对照试验，2539名招募者中981人完成，随机分配至3种模态（engaging voice、neutral voice、text）×3类任务（个人、非个人、开放式）共9个条件，测量孤独感（ULS-8）、社交（LSNS-6）、情感依赖（ADS-9）和问题性使用（PCUS）。关键结果：两类研究均发现高使用强度（如前十分位）与情感依赖指标和较低社交感知相关；情感线索高度集中于少数长尾重度用户，多数用户对话很少触发分类器；RCT中控制使用时长后语音模态与更好的情绪福祉结果相关，但更长的使用时长和初始孤独感与更差结果相关，初始情绪状态是重要的预测因素。语音对情感使用的影响总体上呈现复杂图景。

**阅读价值：**了解大规模平台数据自动分类分析与RCT相结合的研究方法，可用于研究AI情感使用、设计隐私保护的会话分类器，或理解如何针对长尾重度用户而非全平台平均值开展福祉评估。

**证据与限制：**自动分类器可能误分类，长对话存在假阳性偏差（附录A.3有调整分析）；平台数据为观察性研究，无法建立模型行为与用户行为的因果关系；调查存在自选偏差；RCT依赖自我报告量表，28天周期较短，且被分配固定任务和语音可能造成非自然使用模式；分析仅覆盖英文对话；结论不代表临床或心理健康效果，具体统计结果详见配套论文Fang et al. (2025)。

[原文](https://cdn.openai.com/papers/15987609-5f71-433c-9972-e91131f399a1/openai-affective-use-study.pdf)
