---
article_id: b30c5204afc5e5129f9e
source_content_hash: 4f4c98a9bec5827d09fa182752b1881c700a7a8ead8998dae6df4b45478b17f3
generated_at: '2026-11-13T15:09:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4f4c98a9bec5827d09fa
source_anchor: We are now releasing our 774 million parameter model.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:37+00:00'
  source_content_hash: 4f4c98a9bec5827d09fa182752b1881c700a7a8ead8998dae6df4b45478b17f3
---

# OpenAI GPT-2 分阶段发布与社会影响技术报告（2019年8月，774M模型）

报告介绍 OpenAI 对 GPT-2（124M、355M、774M、1.5B 四个参数规模）采取的分阶段发布策略：2019年2月发布124M模型，5月发布355M模型及各规模模型输出数据集，本报告随附发布774M模型，1.5B模型当时仍在考虑中。团队通过监控公开论坛、与安全专家和政府机构交流评估滥用风险，未发现 GPT-2 被直接滥用的证据，仅观察到技术能力有限的讨论；同时与康奈尔大学、Middlebury CTEC、俄勒冈大学、得克萨斯大学奥斯汀分校签订非商业协议开展滥用、检测与偏见研究。检测方面，报告自建的 TF-IDF 逻辑回归基线在 Temperature=1 下对124M模型输出检测准确率88%、对1.5B为74%；Top-K=40 时为97%至93%；对手微调至 Amazon 评论后准确率降至76%。人类检测方面，康奈尔研究显示355M模型精选样本被评“可信”约66%，774M与1.5B样本约75%，与真实《纽约时报》文章相当。偏见探索部分报告了 GPT-2 输出中“criminal”与男性、“God”与基督教、嫌疑人与“白人/黑人”、偏好英语和拉丁字母等关联，附录给出探测示例。报告最后提出发布规范建议：建立权衡决策框架、分布式风险分析基础设施（附模型共享协议模板）和跨组织沟通渠道。

**阅读价值：**了解分阶段发布、合作伙伴协议与威胁评估的完整决策记录，可用于研究大模型负责任发布实践的历史案例；检测准确率数据、检测方法三分类（简单分类器、零样本检测、微调检测）和偏见探测示例可为文本检测与模型偏见审计研究提供基线参考；附录A的模型共享协议要点可作为机构间模型访问协议设计的参考模板。

**证据与限制：**威胁评估基于2019年2月至8月的公开渠道监控，无法覆盖国家级行为者，且监控方法因适应性考虑未公开；检测准确率依赖特定采样设置（Top-K=40等），报告承认先进生成策略（如 nucleus sampling）可能降低检测效果，现有检测均未达99%以上且假设对手能力有限。人类可信度评分来自精选（cherry-picked）样本而非随机输出；偏见分析为初步探索性测试，无标准化偏见度量方法，仅覆盖性别、种族、宗教、语言四类，不代表全部偏见。有益应用多为第三方项目或概念验证（如医疗问答系统作者明确声明非生产系统）。报告仅代表当时 OpenAI 的发布判断，后续发布决策（包括1.5B模型）不在此报告范围内。

[原文](https://cdn.openai.com/GPT_2_August_Report.pdf)
