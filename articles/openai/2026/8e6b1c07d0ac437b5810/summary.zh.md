---
article_id: 8e6b1c07d0ac437b5810
source_content_hash: 6ccf638f6b40f80bed963b43db2ef0438a94d7ff76b6fcfda70081540a11afb1
generated_at: '2026-12-10T07:40:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6ccf638f6b40f80bed96
source_anchor: absorbed nearly twice as much energy as the rectangular blank while
  weighing less and transmitting the same peak force
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-10T07:40:21+00:00'
  source_content_hash: 6ccf638f6b40f80bed963b43db2ef0438a94d7ff76b6fcfda70081540a11afb1
  reading_scope: full_text
---

# 马自达与 OpenAI 合作：用 Astra 优化汽车碰撞安全与空气动力学设计

OpenAI 前置部署工程师与马自达碰撞安全和空气动力学团队合作，用 Astra 在 Siemens NX 建模、HyperMesh 划分网格并运行碰撞仿真。经数十次迭代，Astra 设计的碰撞吸能盒在仿真中吸收能量接近矩形坯料的两倍，重量更轻且峰值力不变。空气动力学方面，Astra 在约24小时内测试数十种前脸面板形状，得到局部压力损失降低12.8%的设计，但整车高保真仿真显示总风阻反而增加，因此团队进一步用四个四智能体团队并行优化2017款马自达 CX-5 整车气动，经 OpenFOAM 仿真估计风阻降低9.3%。

**阅读价值：**了解 AI 智能体在汽车工程设计中的实际工作流：自主建模、网格划分、仿真分析、迭代设计，以及用代理模型绕过高保真仿真瓶颈的具体做法，可借鉴到结构或气动优化类工程场景。

**证据与限制：**吸能盒能量吸收与风阻降低均为仿真结果，博客未报告实车实验验证；前脸改进使整车总风阻增加，说明局部优化不等于整车收益。代理模型预测误差基于 DrivAerML 数据集的参考车型，博客指出代理模型误差可能被智能体利用，预测可靠性仍依赖仿真数据质量。

[原文](https://openai.com/index/mazda-openai-automotive-design-astra)
