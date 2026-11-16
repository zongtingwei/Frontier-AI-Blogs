---
article_id: 4606c8869e887acedc95
source_content_hash: ace19b1dd60b5dbb378734e715b350d477b80ff5c75079b5a4c758db203521a8
generated_at: '2026-11-16T11:07:01+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: ace19b1dd60b5dbb3787
source_anchor: expert physicians performed better than the AI system overall
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:01+00:00'
  source_content_hash: ace19b1dd60b5dbb378734e715b350d477b80ff5c75079b5a4c758db203521a8
  reading_scope: full_text
---

# AI co-clinician：面向医疗协作场景的AI研究计划

Google DeepMind宣布AI co-clinician研究计划，提出在医生临床监督下AI作为护理团队成员辅助患者的“三方护理”设想。在98个真实初级保健查询的盲评中，系统97例无关键错误，优于两种医生常用AI工具；在RxQA OpenFDA开放问答（非选择题）设定下超过其他前沿模型。基于Gemini和Project Astra的实时多模态模拟远程医疗研究（20个合成场景、10名医生扮演患者）显示，AI在140项会话技能评估中有68项达到或超过初级保健医生水平，但专家医生在识别危险信号和关键体格检查上整体更优。

**阅读价值：**了解医疗AI在医生端证据综合、用药问答和患者端实时多模态交互的具体评测方法与结果，以及双智能体安全架构（Planner监督Talker）设计。

**证据与限制：**所有评测基于模拟和合成场景，尚未用于真实诊断治疗；博客明确声明现阶段研究合作不用于疾病诊断治疗或提供医疗建议；远程医疗比较为接口盲法交叉仿真研究。

[原文](https://deepmind.google/blog/ai-co-clinician)
