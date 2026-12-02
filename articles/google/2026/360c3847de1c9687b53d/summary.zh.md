---
article_id: 360c3847de1c9687b53d
source_content_hash: ad62439d25a64b92ded35135961d53f640954c2184742ea88a009e7a86e805b8
generated_at: '2026-12-02T01:47:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ad62439d25a64b92ded3
source_anchor: 'more tasks succeed and the number

  of tokens and model calls necessary to complete tasks is reduced'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:47:53+00:00'
  source_content_hash: ad62439d25a64b92ded35135961d53f640954c2184742ea88a009e7a86e805b8
  reading_scope: full_text
---

# Google DeepMind Science Skills for Antigravity技术报告：面向生物学工作流的Agent技能包与评测

报告介绍Google DeepMind Science团队为Antigravity智能体平台构建的一组经质量测试的科学技能（Science Skills），基于跨厂商的Agent Skills标准，以指令文件、脚本和API方式接入约40个资源。技能分四类：基因组/转录组/调控生物学（11个，如AlphaGenome、ClinVar、gnomAD、GTEx、JASPAR）、蛋白质组与结构生物学（10个，如AlphaFold Database、InterPro、PDB、UniProt）、化学信息学与临床转化（5个，如ChEMBL、PubChem、OpenTargets）、文献/通路/本体（8个，如PubMed、Reactome），另有workflow-skill-creator支持从人工演示生成自定义技能。质量测试分单元测试、多技能协作的workflow测试、不依赖特定技能的67项内部能力测试（LLM autorater评估）。在67项测试上，加技能后Gemini 3 Flash可靠性从49%升至93%，Gemini 3.1 Pro从67%升至91%；平均token消耗降低约2倍（Flash：13,952降至6,827；Pro：5,828降至3,588）。外部基准BioReason上仅评VEP子集（因KEGG许可限制），Flash加技能后VEP-Coding从41.4%升至60.9%，VEP-Non-SNV从46.6%升至81.6%。报告还指出限制：Agent Skills标准不含可复现执行环境（团队采用uv包管理器缓解）、覆盖范围有限、评测未包含长时间多步工作流。

**阅读价值：**可用于了解如何通过结构化技能（指令+脚本+数据资源）提升科学智能体的可靠性和token效率；技能均基于公开API，源码托管于GitHub（google-deepmind/science-skills），研究者可参照其分层测试方法（单元/工作流/能力测试）构建和验证自己的agent技能包，或直接使用其中的生物数据库访问与工作流自动化技能。

**证据与限制：**所有可靠性、token效率与BioReason数据为报告方自评结果，内部67项测试由LLM autorater判分，任务规模有限且为报告方自行选择；BioReason仅评测VEP两个子集、仅用Gemini 3 Flash模型；能力测试为二值评分，不覆盖长时程、复杂多步工作流；技能依赖外部数据库API的可用性与服务条款，执行环境标准化带来额外约束；结果仅反映报告发布时（2026-05）的状态。

[原文](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_skills_for_antigravity_towards_efficient_and_reliable_scientific_workflows.pdf)
