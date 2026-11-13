---
article_id: 76b298fcbda2dde93a3b
source_content_hash: a2c30e3b009a0d46783a1babd93c0d3ab66db902b2bef86c982501393f6e9793
generated_at: '2026-11-13T15:01:45+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: a2c30e3b009a0d46783a
source_anchor: We have not yet tested whether any binder neutralizes its toxin, either
  in functional assays or in vivo.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:01:45+00:00'
  source_content_hash: a2c30e3b009a0d46783a1babd93c0d3ab66db902b2bef86c982501393f6e9793
---

# Claude从头设计蝎毒毒素蛋白结合剂报告

报告评估Claude能否从头设计针对五种钠通道蝎毒毒素Cn2、Ts1、AaH II、AaH I和LqhIII的结合蛋白。研究团队给定初始提示并作四次跟进，Claude选择表位热点、工具和筛选阈值，生成318,484个设计，经三种结构预测模型共折叠评分后选出180个，再协作补充31个；Adaptyv Bio与Twist Bioscience以SPR、反向BLI、竞争和脱靶实验检测211个设计。17个满足结合标准：Cn2为7个、AaH II和AaH I各4个、LqhIII为2个，Ts1为0个。最强Cn2-B1在两实验室的KD上限分别约3.1和1.7 nM，并与靶向通道结合位点的中和抗体片段LR竞争；151个多毒素设计均未对一种以上毒素达标。最终计算分数可区分设计组间成功率，但组内不能可靠挑出结合剂。

**阅读价值：**为AI代理驱动的蛋白结合剂设计提供从提示、计算筛选到双实验室验证的完整案例，可用于复算筛选指标、比较单毒素与多毒素策略，并优先安排Cn2-B1等候选的天然毒素结合、膜片钳和动物实验；公开的序列与测定数据也可用于方法基准测试。

**证据与限制：**目前仅是针对活性未记录的重组毒素所得的体外结合证据，未验证毒素中和、体内保护、免疫原性、血清半衰期、热稳定性或生产成本，不能据此推断抗蛇蝎毒疗效。KD重复有限且部分为上限，LqhIII仅由单实验室测定；Cn2-B1和AaHI-B4出现卵清蛋白脱靶信号，部分毒素缺少有效阳性对照。研究也无专家或固定流程基线，无法分离Claude与设计工具的贡献或证明其节省时间和成本。

[原文](https://www-cdn.anthropic.com/31ac578806cffd8b3d92d8affe6edc4c04d502e1.pdf)
