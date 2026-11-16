---
article_id: 969044f63ea6bfa4b049
source_content_hash: b8c3e740cf8cab22a79ba96bfbe6219cbed22afc4d58865c77c788335288be52
generated_at: '2026-11-16T11:07:28+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: b8c3e740cf8cab22a79b
source_anchor: 3.5 Flash Cyber found 55 unique confirmed issues, compared to 47 found
  by mainline 3.5 Flash and 36 found by Opus 4.6
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:28+00:00'
  source_content_hash: b8c3e740cf8cab22a79ba96bfbe6219cbed22afc4d58865c77c788335288be52
  reading_scope: full_text
---

# 发布 Gemini 3.5 Flash Cyber：轻量级网络安全模型

博客介绍 Google 基于 3.5 Flash 微调推出的轻量级网络安全模型 Gemini 3.5 Flash Cyber，用于快速发现、验证并修复软件漏洞，可被 CodeMender 多次调用以扫描大量代码路径。评测显示：在 CyberGym 基准上，单份报告最多调用五次的配置取得与显著更大模型相当的性能；在 Big Sleep 团队针对 Chrome、Safari 等复杂代码库的独立评测中显著超越主线 3.5 Flash 和 3.6 Flash；在 Chrome 生产提交扫描管线中相比 3.5 Flash 有显著提升；在 V8 引擎固定调用次数测试中发现55个独特确认问题，高于 3.5 Flash 的47个和 Opus 4.6 的36个。该模型已用于 Google 内部 Chrome、Android、Cloud、Ads、YouTube 代码库，并在2小时内发现远程代码执行与内存损坏漏洞。

**阅读价值：**提供轻量级安全模型在高频扫描、提交管线等场景的基准数据与实际部署案例，可用于评估低成本高频漏洞扫描架构的可行性。

**证据与限制：**CyberGym 竞品结果来自厂商自报分数；多数基准未公开漏洞细节，V8 测试限于固定调用次数；该模型通过有限访问试点计划仅向政府与可信伙伴开放，部分较新竞品模型因安全护栏拒答而未列入对比。

[原文](https://deepmind.google/blog/introducing-gemini-3-5-flash-cyber)
