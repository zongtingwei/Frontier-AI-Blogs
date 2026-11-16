---
article_id: c9753f8510c021d17168
source_content_hash: 745975d0e14c5bc29e986dfc56d54b7b34f025b51b473334edf768d409dc04ec
generated_at: '2026-11-16T15:47:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 745975d0e14c5bc29e98
source_anchor: We trained a DLS using CXRs from 9 countries spanning Africa, Asia,
  and Europe
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:34+00:00'
  source_content_hash: 745975d0e14c5bc29e986dfc56d54b7b34f025b51b473334edf768d409dc04ec
  reading_scope: full_text
---

# 基于胸片的肺结核检测深度学习系统：覆盖10个国家的国际研究报告

报告介绍Google Health开发的深 度学习系统（DLS），通过胸片（CXR）检测活动性肺结核。系统由三个模块组成：Mask RCNN肺部裁剪模型、SSD检测模型识别结节、空洞、胸腔积液等TB相关影像特征，以及基于EfficientNet-B7加注意力池化的分类模型，并用noisy student半监督学习利用超过15万张无标注南非胸片。训练使用来自欧洲、印度、南非等9国共160,187张图像，并在550,297张图像上做大规模预训练。在来自中国、印度、美国、赞比亚共1,262张图像的合并测试集（217例经培养或GeneXpert确认的TB阳性）上，DLS的AUC为0.90（95%CI 0.87-0.92）；在预设操作点0.45处，敏感性88%高于9位印度放射科医生（中位74%，p<0.001），特异性79%与印度医生（中位86%）非劣效（p=0.003），与5位美国放射科医生亦非劣效。匹配分析中16项有15项非劣效。在90%敏感性下特异性为77%，70%特异性下敏感性为93%，满足WHO目标。HIV阳性亚组AUC降至0.81（阴性组0.92）。南非矿区独立测试集上结果趋势一致。模拟显示以DLS作为NAAT（GeneXpert）前的分诊工具，在1-10%流行率下每个阳性病例检出成本可降低约40-80%（按印度数据集表现为73-82%）。

**阅读价值：**用于了解多国验证的TB筛查CAD系统的架构设计（裁剪+检测+注意力池化分类、noisy student）、与放射科医生的多读者多病例统计比较方法（Obuchowski-Rockette-Hillis非劣效检验）、操作点按地区校准的策略，以及AI分诊降低GeneXpert确认检测成本的模拟框架。

**证据与限制：**研究为回顾性，作者指出需前瞻性验证；测试集流行率相对较高，低流行率人群表现未评估；多个数据集缺少HIV状态和症状变量，亚组分析不完全；成本分析为模拟，假设DLS性能不受流行率变化影响；痰涂片亚组仅12例涂阳、14例涂阴；DLS未接触临床信息而放射科医生可获取； Zambia数据集因预先经CAD4TB筛查富集了影像异常的TB阴性病例，特异性非劣效检验未通过（p=0.504）。

[原文](https://arxiv.org/pdf/2105.07540)
