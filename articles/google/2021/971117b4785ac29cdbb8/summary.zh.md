---
article_id: 971117b4785ac29cdbb8
source_content_hash: 59166db449ed1854de3ae791bc9aa281ef5a8db790210382491b4296ee1ce954
generated_at: '2026-11-16T15:44:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 59166db449ed1854de3a
source_anchor: achieves expert-level performance in delineating 21 distinct head and
  neck OARs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:45+00:00'
  source_content_hash: 59166db449ed1854de3ae791bc9aa281ef5a8db790210382491b4296ee1ce954
  reading_scope: full_text
---

# DeepMind技术报告：基于3D U-Net的头颈部放疗危及器官自动分割及surface DSC新指标

该技术报告介绍一个基于残差3D U-Net的深度学习模型，用于头颈部放疗计划CT中21个危及器官（OAR）的自动勾画。模型在UCLH 663例去标识CT扫描上训练，使用Adam优化器训练12万步、batch size 32（32 GPU），采用正则化top-k-percent二元交叉熵损失及大量数据增广。报告同时提出新指标surface Dice similarity coefficient（surface DSC）：以器官特定容差τ衡量两分割表面的重合度而非体积重合，τ取自三位资深肿瘤科医生间观察者差异的第95百分位。在UCLH测试集（21例扫描，每位患者由两名独立标注者加肿瘤科医生仲裁形成金标准）上，模型与至少4年经验的放射技师表现相当；在TCIA开源测试集（28例，来自美国不同中心）上，21个OAR中19个达到人为设定的专家一致性阈值，仅右侧晶状体和脑干表现较差，报告归因于部分扫描图像质量低及脑干边界定义不明确。在PDDCA测试集上也给出了体积DSC结果，并与大量已发表工作的体积DSC进行了汇总对比。报告开源了surface DSC代码和带标注的TCIA测试集数据。

**阅读价值：**可用于了解医学影像分割的严谨临床评测设计：独立双专家金标准、器官特定容差、以及针对勾画修正工作量设计的surface DSC指标；surface DSC开源实现和标注数据可被后续分割研究直接复用；报告中的文献汇总表便于比较头颈部OAR分割的已有方法。

**证据与限制：**报告为回顾性研究，未测量实际临床中的时间节省或对患者结局的影响，作者明确表示需后续临床研究验证；仅覆盖规划CT，未纳入MRI/PET，部分OAR（如视交叉、口腔）因数据不足被排除；测试集不含受保护特征信息，无法分析交叉性公平性；ground truth标注者数量有限，可能偏向特定Brouwer Atlas解读；不同研究的体积DSC因数据集和标注协议差异难以直接比较。

[原文](https://arxiv.org/pdf/1809.04430)
