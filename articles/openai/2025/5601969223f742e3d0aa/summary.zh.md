---
article_id: 5601969223f742e3d0aa
source_content_hash: 8bd393216b12097cd0769b877e91e27514f6bcbd52018b813700a088dda1f7f5
generated_at: '2026-11-13T14:57:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8bd393216b12097cd076
source_anchor: This latest report outlines some of the trends and features of our
  AI-powered work
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:57:31+00:00'
  source_content_hash: 8bd393216b12097cd0769b877e91e27514f6bcbd52018b813700a088dda1f7f5
---

# OpenAI 2025年2月恶意使用模型干扰报告：八个威胁行为案例

报告是OpenAI发布的威胁情报更新，总结其发布公开威胁报告一年来检测、干扰和披露模型恶意使用的工作。方法上结合传统调查手段与OpenAI自有AI工具识别滥用，并强调与上游服务商（托管、软件开发者）、下游平台（社交媒体）及开源研究者的信息共享可放大防御效果。报告含八个案例：“Peer Review”（疑似中国来源账号，用模型生成社交媒体监听工具“千阅境外舆情AI助手”的销售描述、调试代码，代码使用Meta llama3.1:8b，未见在OpenAI模型上运行）；“Sponsored Discontent”（疑似中国来源，生成批评异见人士Cai Xia的英文评论及反美西班牙语长文，首次观察到成功植入拉美主流媒体，Breakout Scale评为4级）；与朝鲜IT劳工计划特征一致的虚假就业骗局（生成简历、推荐人身份、面试应答及入职后代码编写）；柬埔寨来源“杀猪盘”翻译诈骗（目标多为40岁以上男性，涉及LINE、Facebook等平台）；伊朗影响行动关联（同一账号同时为IUVM与STORM-2035生成内容，提示此前未被报告的操作者层面关联，实际互动量极低）；疑似DPRK关联的网络威胁行为者（研究RDP暴力破解、RAT工具，暴露的staging URL经共享后已被多家安全厂商检测）；针对加纳总统选举的秘密影响行动“Empowering Ghana”（自评互动多为伪造，粉丝疑被灌水，评为2级）；以及柬埔寨来源的乌尔都语—英语“任务”刷评诈骗。多数账号已被封禁，调查发现已与Meta等同行及相关部门共享。

**阅读价值：**可用于了解AI公司在威胁检测中的独特视角、威胁行为者滥用LLM的典型工作流程（影响行动、诈骗、网络入侵、监控工具开发各阶段的实际提示与产出），以及行业间共享情报（如staging URL、行业线索转介）如何转化为实际检测与防护。安全团队、平台方和政策研究者可据此设计检测点与合作机制。

**证据与限制：**所有结论基于OpenAI自身平台可见性，行为者位置、国籍和多数为“疑似/可能”判断，文中多次声明无法独立验证工具是否实际部署、交易是否完成或内容实际触达人数；影响评估依赖Breakout Scale主观评级，需其他利益相关方输入；对非OpenAI模型上运行的活动无可见性。

[原文](https://cdn.openai.com/threat-intelligence-reports/disrupting-malicious-uses-of-our-models-february-2025-update.pdf)
