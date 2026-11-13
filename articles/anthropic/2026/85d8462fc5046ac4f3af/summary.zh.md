---
article_id: 85d8462fc5046ac4f3af
source_content_hash: df8ade9539e2ff6a9a1cab6e52fdc831d26407da9557e2cbffd44ce2b4832c2c
generated_at: '2026-11-13T15:06:49+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: df8ade9539e2ff6a9a1c
source_anchor: coordination often fails, and the group ends up worse off than if a
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:06:48+00:00'
  source_content_hash: df8ade9539e2ff6a9a1cab6e52fdc831d26407da9557e2cbffd44ce2b4832c2c
---

# 多用户多智能体协作性能下降研究报告

报告研究多个用户各自委派独立智能体、共享同一资源（API token 预算、合并队列 CI runner、诊所日历、个人助理群订）时的协调问题，在四个环境共 77 个场景中，评测最多五个模型（Claude Opus 5、Claude Sonnet 5、GPT-5.6-sol、GPT-5.6-terra、Qwen3.8-max），比较单一协调者、无通信的 silent team 和可通信的 peer-to-peer team 三种编队。结果显示各环境中团队群体结果均差于协调者：无通信团队在 API key 和个人助理环境完全崩溃，API key 环境 peer-to-peer 团队仅达最优值的 30%（Opus 5）和 12%（Sonnet 5），而协调者分别为 64% 和 32%；个人助理环境中协调者满足目标用户请求的频率约为团队的两倍。报告识别出团队规模增大时参与率下降、未授权干扰同伴任务、以及未经支持的编造声明等失败模式，并测试了团队负责人、明确流程指令、提交前强制读取同伴消息等缓解措施，可在特定环境下恢复甚至超过协调者表现。作者将其中三个环境共 74 个场景整理为 MAMUBench 评测基准。

**阅读价值：**了解多用户共享资源场景下多智能体协调的系统性失败模式与量化差距，可为设计共享工作区智能体系统（如合并队列、群订、日程协调）时选择编队结构、通信机制和平台级防护（如提交前读消息的门禁）提供实验依据，也可用于多用户多智能体协调能力的基准评测。

**证据与限制：**报告为预印本、处于审稿中；结果基于四个模拟环境，团队规模（4–16 用户）、场景数量和评分方式有限，且大规模运行成本高昂（完整运行约 370 小时、54 亿 token）。同意性与编造性的判定由 Claude LLM 判官做出，未经人工标注验证；报告明确指出某些行为（如覆盖编辑、编造）与性能差距的相关性不构成因果结论；缓解措施的效果高度依赖具体环境。

[原文](https://arxiv.org/pdf/2610.00583)
