---
article_id: afd2d1340446eeb32619
source_content_hash: 161988878e38897dd23262dfce492b33155f6e77fa51b4ab7f2beab319513e73
generated_at: '2026-12-13T12:35:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 161988878e38897dd232
source_anchor: models are rapidly reducing the required resources, time, and skill
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:39+00:00'
  source_content_hash: 161988878e38897dd23262dfce492b33155f6e77fa51b4ab7f2beab319513e73
  reading_scope: full_text
---

# AI加速攻防背景下的安全防护计划准备建议

博客介绍Anthropic安全团队基于Project Glasswing实践提出的七项防护建议：用CISA KEV目录和EPSS优先级缩短补丁窗口、为漏洞报告量级增长做准备、在CI中加入静态分析与AI辅助代码审查、主动扫描自有代码库中的存量漏洞、采用零信任与硬件绑定凭证等“假设已失陷”设计、维护暴露面清单并用AI做外部红队测试、缩短事件响应时间。博客还给出向开源维护者提交漏洞报告的质量标准，以及无安全团队的小型组织的简化行动清单。

**阅读价值：**安全团队可直接按七项建议逐项对照自查，博客附有KEV、EPSS、SLSA、OpenSSF Scorecard、MITRE ATT&CK等参考框架表，适合用于制定补丁优先级流程、AI漏洞扫描试点和应急变更授权流程。

**证据与限制：**博客对“24个月内漏洞发现量将大幅增加”属官方预测而非实测数据；文中AI辅助场景（如自动分诊、补丁生成、自主红队）的描述基于Anthropic自身观察，未附具体量化效果数据，采用时需自行验证；模型名称Claude Mythos Preview为当时发布信息。

[原文](https://claude.com/resources/articles/preparing-your-security-program-for-ai-accelerated-offense)
