---
article_id: d6f3f843859f3e808a7c
source_content_hash: 9775fd8918cd11b2c21d1033cbf3071b9bbf1fa11a988389f732b4b5e5f74d5b
generated_at: '2026-11-16T11:29:52+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 9775fd8918cd11b2c21d
source_anchor: When using a single CT scan for diagnosis, our model performed on par
  or better
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:29:52+00:00'
  source_content_hash: 9775fd8918cd11b2c21d1033cbf3071b9bbf1fa11a988389f732b4b5e5f74d5b
  reading_scope: full_text
---

# 利用三维胸部 CT 预测肺癌：模型评测与临床验证计划

博客介绍发表于 Nature Medicine 的肺癌预测研究：模型利用当前及可用的既往胸部 CT，结合三维建模识别肺结节并输出整体恶性风险预测。研究使用45,856例去标识化筛查病例，以第二个数据集验证，并与6名美国认证放射科医生比较；官方报告单次 CT 条件下表现相当或更好，多检出5%的癌症病例、假阳性检查减少超过11%，AUC 为94.4%。团队表示仍需进一步临床验证。

**阅读价值：**为研究三维影像建模、纵向 CT 信息利用和医生对照评测提供参考，并展示如何将模型性能与后续临床验证分开讨论。

**证据与限制：**这些数字是研究中的模型评测结果，不能直接推出改善生存率或临床净获益；博客未澄清5%和超过11%的变化是相对比例还是百分点，且明确临床影响与实用性仍待研究。

[原文](https://blog.google/innovation-and-ai/technology/health/lung-cancer-prediction)
