---
article_id: 7775b15f26fe8d43e384
source_content_hash: 4e78f7b71485c67c1c0c835d9a43d732c48c1ec67f6f212b082d5af0fe807179
generated_at: '2026-11-13T15:32:13+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 4e78f7b71485c67c1c0c
source_anchor: we find that 708 are correct instances of social security numbers,
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:32:13+00:00'
  source_content_hash: 4e78f7b71485c67c1c0c835d9a43d732c48c1ec67f6f212b082d5af0fe807179
---

# 大语言模型如何改变漏洞利用与网络攻击获利的经济条件

报告以经济收益为动机的网络犯罪团体为威胁模型，用“单次收益×受影响数量−漏洞开发成本”的简化框架，研究大语言模型能否降低冷门软件的漏洞发现成本，并使针对个人的攻击规模化；实验涵盖敏感信息识别、浏览器扩展审计，以及假设设备或服务器已被入侵后的自动化操作。报告在Enron邮件中发现，模型识别出超过600个密码，精确率超过95%，传统工具则识别出略多于300个、精确率不足70%，但模型处理成本约60至100美元，基线仅1.5美元；在JFK扫描文件中，模型提出767个不同的潜在社会安全号码，人工确认708个，精确率为92.3%；对200个小型Chrome扩展的分析标记54个疑似漏洞案例，人工验证19个，其中3个为高严重性。服务器实验中，模型在五种应用中均完成认证逻辑定位及凭据记录代码修改，但一种未能自动重启；报告据此提出加强敏感信息挖掘检测、推理活动识别和模型API滥用监测，同时强调这些主要是概念验证，当时攻击成本仍可能妨碍获利，未来规模化风险属于基于成本趋势的推断。

**阅读价值：**可作为安全团队扩展威胁建模的参考：将冷门扩展、跨文档隐私推断及入侵后的自适应操作纳入评估，并比较检测效果、人工复核负担与推理成本。报告提出的分层防御方向可用于设计后续实验，但尚不能视为经过验证的防御方案。

**证据与限制：**Enron数据年代较早，个人照片仅来自一名作者，扩展样本也受代码大小和用户量筛选限制，不能直接推广至现代用户总体。部分实验预先假设攻击者已取得权限，扩展漏洞依赖人工验证，XSS实验由人工传递模型操作；银行案例仍受新收款人双因素确认保护，并未证明实际盗转成功。社会工程、物联网等后续情景未开展实证验证，经济模型也未证明现实犯罪收益。

[原文](https://arxiv.org/pdf/2505.11449v1)
