---
article_id: 9b0d9ef81020bc90fe14
source_content_hash: 499b1a72a1db8343f09d05eb3aa2b9fcf9d58bad69a4f2f45f4178566f219c6d
generated_at: '2026-12-29T00:53:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 499b1a72a1db8343f09d
source_anchor: HyDeNovo-1.0 is a general-purpose model for biomolecular design that
  jointly generates protein sequences
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-29T00:53:14+00:00'
  source_content_hash: 499b1a72a1db8343f09d05eb3aa2b9fcf9d58bad69a4f2f45f4178566f219c6d
  reading_scope: full_text
---

# HyDeNovo-1.0 技术报告：蛋白质序列与全原子结构联合生成的生物分子设计模型

报告介绍腾讯混元 Hyra 团队的 HyDeNovo-1.0，一个联合生成蛋白质序列与全原子结构的生物分子设计模型。模型用 Bio-VA-VAE 分词器将每个残基编码为 Cα 坐标加 32 维向量（147 种分子类型），生成器为 213.8M 参数的流模型，共 471.0M 参数，经流匹配预训练、Flow-DPO 偏好对齐与多模态偏好训练（MPT，1,297 对、126 任务）。评测用 AF3 打分，33,600 个设计、200 次尝试/条件，167/168 个条件至少一个通过；24 个蛋白靶标全覆盖，骨架与全原子输入通过率分别为 32.0% 和 29.2%，配体严格标准 30.8%（77/77 靶标），M-CSA 催化基序 15.0%，DNA 双链仅 2-3%。MPT 使单体的全α结构占比从 77.1% 降至 48.4%、整体通过数从 149 降至 135。

**阅读价值：**可了解联合序列-结构生成模型的残基表示与 Flow-DPO 偏好训练方法，以及大规模 AF3 评测的设计基准数据（通过率、簇产出、生成耗时约 15.9 s/设计）；消融结果（MPT 对折叠多样性与催化基莫通过率的影响、扩展对齐导致链断裂）对蛋白设计工作流的候选选择与训练调度有参考价值。

**证据与限制：**全部结果为计算评测（AF3 等预测器打分），结合、选择性与催化活性未经实验验证；AF3 参与偏好标注，跨预测器一致性部分反映训练目标；DNA 仅 3 个靶标，结果为描述性；部分对比方法采样深度与计算成本不同，速度比较不具直接可比性；模型对环肽首尾共价闭合无原生支持。

[原文](https://raw.githubusercontent.com/Tencent-Hunyuan/Hyra-results/main/AI4Science/hydenovo/HyDeNovo_Technical_Report.pdf)
