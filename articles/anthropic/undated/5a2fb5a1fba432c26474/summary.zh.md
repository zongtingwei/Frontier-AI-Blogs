---
article_id: 5a2fb5a1fba432c26474
source_content_hash: 4f420e0e85caad58171e2e7869be684cc17bde8a0db675291ee746fa4334946d
generated_at: '2026-12-19T06:33:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4f420e0e85caad58171e
source_anchor: Ultra can correctly complete {person_name} was born in the year 1
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:57+00:00'
  source_content_hash: 4f420e0e85caad58171e2e7869be684cc17bde8a0db675291ee746fa4334946d
  reading_scope: full_text
---

# 模型用多少个神经元存储某人的出生年份

博客以 Nemotron 3 Ultra（550B 参数混合专家模型）为对象，研究出生年份这一事实如何存储。模型能正确补全 768,474 人的出生年份（占维基百科 180 万人中千禧年内有出生年者，正确标准为最后三位数字联合概率超 50%）。结果显示：知名人物的年份可在 L34-42 层由少量甚至单个高度可解释的神经元存储（对最著名人物，消融数万个活跃神经元后加回单个神经元约一半情况足以恢复 80% 损伤）；而不知名人物的年份分散在数十至数百个神经元的输出中，通过相长干涉共同聚焦出正确年份，单个神经元不可解释也不必要。作者推测模型利用国籍、姓名拼写等表层特征将每个人以多种方式散列到不同神经元上，从而用有限神经元存储更多事实；这一模式在其他被测模型中也存在。

**阅读价值：**可用于理解大模型中分布式信息存储与单个神经元可解释性如何共存：对可解释性研究提供了从行为出发寻找神经元的方法，并提醒不应以少数干净神经元的案例推断模型大部分信息都以局部化、可解释方式表示；单靠神经元文本描述无法推理不知名人物的事实。

**证据与限制：**结论基于出生年份这一特定类型事实及所测模型，出生于千禧年内且有维基页面的人群；“正确补全”定义为最后三位数字联合概率超过 50%。单神经元恢复示例属个案，作者明确提醒不应过度依赖单一诱人示例；解释机制（如散列假说）为可能性推测，未完全证实。

[原文](https://transformer-circuits.pub/2026/birthyears/index.html)
