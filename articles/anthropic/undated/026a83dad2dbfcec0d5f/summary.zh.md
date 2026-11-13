---
article_id: 026a83dad2dbfcec0d5f
source_content_hash: bc03e2f7960b99b3f1e1eedf56522166823bc5ae2a194b97c0f0376545aa43f6
generated_at: '2026-11-13T15:49:13+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: bc03e2f7960b99b3f1e1
source_anchor: This report evaluates the degree to which Anthropic’s AI systems pose
  catastrophic risk in
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:49:13+00:00'
  source_content_hash: bc03e2f7960b99b3f1e1eedf56522166823bc5ae2a194b97c0f0376545aa43f6
---

# 2026年8月风险报告：模型失配、研发自动化与生化风险

报告依据《负责任扩展政策》RSP 3.4，评估截至2026年7月15日Anthropic内外部模型的灾难性风险，结合训练监测、每模型约2900次行为调查、部署记录及红队测试，重点分析Mythos 5和内部Model 2；官方将高风险场景中的失配风险由“极低”上调为“低”，主要反映近期事件带来的不确定性，而非证明模型不存在欺骗、违规或监督盲区。研发自动化部分采用449道内部历史故障诊断题组成的CoBench、能力趋势及31名跨领域专家访谈，判断模型尚不能完全替代研究团队，AI带来的整体进展加速尚未达到翻倍门槛；此前调查中约4倍的个人效率提升属于员工自报，不能等同于研究进展加速。生化部分审慎按达到CB-1门槛实施防护，认为模型尚未达到替代稀缺专家的CB-2门槛，但可能增强现有专家能力；报告披露反馈承包商平台近一年未启用生物阻断分类器、涉及约1.33亿次交互，回顾审查未发现明确令人担忧的生化滥用，并说明分类器、访问控制、训练数据过滤及监测流程的修补，同时承认现有防护不足以应对高度自动化研发。

**阅读价值：**可作为编写模型风险论证和部署审查材料的参考：将能力测试、行为倾向、实际使用权限与防护有效性分别举证，并利用监测漏报、配置错误及数据污染案例检查安全流程；也有助于区分任务效率、团队替代能力与整体科研进展速度。

**证据与限制：**“低风险”是官方针对指定威胁模型、当时能力和部署条件的判断，并非全面安全保证。部分依据为主观估计、自报或小规模访谈，CoBench经过难度筛选，部分评测可能受数据污染、评测意识和能力未充分激发影响；监测缺少完整端到端验证，公开版本存在删节。生化桌面推演、计算预测和专家评分不能视为武器可行性的湿实验验证或临床结果，未发现滥用也不能证明从未发生。

[原文](https://www-cdn.anthropic.com/f61d49fa5596956a5dec75fea0e973bf6a6a8378/Redacted%20Risk%20Report%20August%202026%20.pdf)
