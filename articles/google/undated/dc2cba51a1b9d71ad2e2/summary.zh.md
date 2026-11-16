---
article_id: dc2cba51a1b9d71ad2e2
source_content_hash: d1650da0d70f1a89b2173fb24f907a3b8e536ca4058808383473acdcdfff524b
generated_at: '2026-11-16T15:47:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d1650da0d70f1a89b217
source_anchor: we apply a novel deep learning architecture to a clinically heterogeneous
  set of three-dimensional optical coherence tomography
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:29+00:00'
  source_content_hash: d1650da0d70f1a89b2173fb24f907a3b8e536ca4058808383473acdcdfff524b
  reading_scope: full_text
---

# De Fauw 等视网膜疾病 OCT 深度学习诊断与转诊报告

报告（De Fauw 等，Nature Medicine 2018 作者版）介绍 DeepMind 与 Moorfields 眼科医院合作开发的两阶段框架：先用 3D U-Net 分割网络将 OCT 扫描转为包含解剖、病理和伪影共 15 类的组织分割图，再用分类网络基于分割图输出四类转诊建议（urgent、semi-urgent、routine、observation only）及十余种伴随病变概率。分割网络仅用 877 例带稀疏人工标注的 Topcon OCT（每扫描约标注 3-5 张切片）训练；分类网络用 14,884 例扫描（7,621 名患者）训练。在 997 名患者的回顾性测试集上，框架转诊错误率为 5.5%，与最佳两位视网膜专科医生（6.7%、6.8%）相当，显著优于其余六位专家的 OCT-only 表现，且未出现把需紧急转诊患者判为仅需观察的严重错误；按专家设定的临床代价加权后，框架的平均罚分低于所有专家。跨设备泛化：直接用于 Heidelberg Spectralis（device type 2）扫描时错误率达 46.6%，仅增加 152 例新设备分割训练、不动分类网络后，在 116 例测试集上错误率降至 3.4%，验证了分割作为设备无关中间表示的设计。多病变诊断 AUC 多数超过 99%、全部超过 96%。框架使用 5×5 的分割与分类模型集成以估计不确定性，并配套可交互的分割可视化查看器。

**阅读价值：**可作为医学影像 AI 系统设计的参考案例：两阶段解耦架构如何降低标注成本并实现跨设备泛化（新设备仅需百余例分割标注即可迁移）、如何用集成模型量化不确定性、如何通过可解释的中间分割图融入临床工作流，以及用回顾性金标准和双侧精确二项检验对比专家水平的评测方法。

**证据与限制：**回顾性研究，金标准依赖事后病历审查而非前瞻性验证；数据来自 Moorfields 一家医院的两种 OCT 设备（37 台），转诊分类映射基于英国 NHS 体系，其他地区和通路适用性未验证；多数病变的评估用八位专家多数投票作为 silver standard，对框架评估存在偏差；分类网络输入仅限 OCT 分割图，不含眼底照片和临床信息，而专家在获得这些信息后部分表现会接近框架；报告作者当时明确指出仍需随机对照试验验证临床效果，代码因含专有组件未开源。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/a-major-milestone-for-the-treatment-of-eye-disease/De%20Fauw%20et.%20al%20Nature%20Medicine%202018.pdf)
