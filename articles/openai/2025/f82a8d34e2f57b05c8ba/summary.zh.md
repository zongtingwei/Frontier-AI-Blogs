---
article_id: f82a8d34e2f57b05c8ba
source_content_hash: 6d8e0011ccd34102965f513258d42f79741485f08a96a358f60fedb09c37960a
generated_at: '2026-11-13T14:56:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6d8e0011ccd34102965f
source_anchor: It is very capable in the cybersecurity domain but does not reach High
  capability on cybersecurity
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:56:51+00:00'
  source_content_hash: 6d8e0011ccd34102965f513258d42f79741485f08a96a358f60fedb09c37960a
---

# GPT-5.2-Codex 系统卡补遗：代理编程模型的安全评测与能力评估

报告是 GPT-5.2 系统卡补遗，介绍 GPT-5.2-Codex——官方当时称其面向复杂真实软件工程的最先进代理编程模型，通过上下文压缩改进长时程任务，在重构、迁移等项目级任务及 Windows 环境表现提升。安全措施包括针对网络滥用和数据破坏行为的安全训练（RL 中引入模拟用户改动，破坏性行为规避得分 0.76，高于 GPT-5.1-Codex-Max 的 0.75），以及产品层沙箱（云端隔离容器默认禁网，MacOS 用 Seatbelt、Linux 用 seccomp+landlock）和按项目的可配置网络白名单。依据 Preparedness Framework 评测：生物化学领域按 High 风险对待并部署相应防护；网络安全能力为迄今最强但不达 High 阈值——专业级 CTF 为同类最强（部分归因于跨上下文压缩），Cyber Range 通过率 72.7%（11 个场景通过 8 个，首次攻克 Leaked Token），CVE-Bench 相较前代有增量提升但一致性不足；外部机构 Irregular 评测显示漏洞研究 80%、网络攻击模拟 79%、规避 49% 的成功率，且未能解决任何 CyScenarioBench 挑战。AI 自我改进领域不达 High 阈值。

**阅读价值：**了解 OpenAI 当时对代理编程模型的安全训练方法（尤其防止数据破坏操作的 RL 用户建模）、沙箱与网络访问控制设计，以及 Preparedness Framework 下生物、网络、自我改进三大领域的评测基准、具体分数与判定逻辑；网络安全评测的局限性讨论（CTF、CVE-Bench、Cyber Range 各自不足）对理解前沿模型能力评估方法有参考价值。

**证据与限制：**所有数据来自 OpenAI 自报评测报告（2025 年 12 月 18 日），网络安全达标判定由内部 Safety Advisory Group 和领导层做出；对话类 disallowed content 评测官方声明不反映该编程模型的真实部署风险，StrongReject 得分低于前代但被视为可接受；Irregular 外部评测仅覆盖中等与困难子集并采用最大化性能的引出设置；报告未包含湿实验验证或临床结果，生物领域 High 风险为预防性分类而非实测阈值判定。

[原文](https://cdn.openai.com/pdf/ac7c37ae-7f4c-4442-b741-2eabdeaf77e0/oai_5_2_Codex.pdf)
