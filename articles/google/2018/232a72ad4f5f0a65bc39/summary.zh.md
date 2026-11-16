---
article_id: 232a72ad4f5f0a65bc39
source_content_hash: ac0bed5607500b362827ef50c7e970a889bdd5fee72f447a0ee1a1a9cd2ed4b5
generated_at: '2026-11-16T11:11:59+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: ac0bed5607500b362827
source_anchor: This segmentation process is an essential but time-consuming step when
  planning radiotherapy treatment.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:59+00:00'
  source_content_hash: ac0bed5607500b362827ef50c7e970a889bdd5fee72f447a0ee1a1a9cd2ed4b5
  reading_scope: full_text
---

# AI辅助头颈癌放疗分割与计划

DeepMind与UCLH合作的早期结果显示，AI对头颈癌医学扫描的勾画分割可达到接近专家临床人员的水平，且耗时仅为人工过程的一小部分，目标是为放疗计划勾画治疗区和需避开的健康组织。团队还开源了更贴近临床流程的表面距离指标和来自模型未见站点的高质量分割测试集，下一步拟通过人工评估检验算法在临床环境中的表现。

**阅读价值：**研究者可复用其公开指标与测试集评估自动分割，并参考其从离线泛化测试转向临床人工评估的路径。

**证据与限制：**结果仍属早期研究，尚未证明系统能在真实临床环境运行，也未验证缩短诊断至治疗等待时间、支持自适应放疗或改善患者结局。

[原文](https://deepmind.google/blog/using-ai-to-plan-head-and-neck-cancer-treatments)
