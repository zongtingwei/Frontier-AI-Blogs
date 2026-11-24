---
article_id: fd8f56a099cd1085922e
source_content_hash: 25a92767577b30fced441b7002f6a3547bdaa3bc219dd537c25edc3c3d69c051
generated_at: '2026-11-24T06:25:33+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 25a92767577b30fced44
source_anchor: 'Our best AOs match or exceed white-box

  baselines on all four tasks and the best overall baseline on 3 of 4'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:25:33+00:00'
  source_content_hash: 25a92767577b30fced441b7002f6a3547bdaa3bc219dd537c25edc3c3d69c051
  reading_scope: full_text
---

# Activation Oracles：训练LLM作为通用的激活解释器技术报告

该报告提出Activation Oracles（AO），即通过Latent Interpretation Tuning训练LLM，使其直接接受目标模型的激活向量作为输入并用自然语言回答任意问题。训练数据混合了三类任务：基于Pan et al.（2024）的系统提示问答（SPQA）、7个二元分类任务、以及可无限生成的自监督上下文预测任务，共约100万样本（约6500万token），使用LoRA训练，Qwen3-8B约需10 H100小时，Llama-3.3-70B约需90 H200小时。注入机制采用层1之后的范数匹配加法式转向，支持单token、多token、不同层（25%/50%/75%深度）及激活差向量等灵活输入。在三个开放权重模型（Qwen3-8B、Gemma-2-9B-IT、Llama-3.3-70B-Instruct）和一个闭源模型（Claude Haiku 3.5）上评测。四个下游审计任务结果显示：在三个保密任务（Taboo、User Gender、Secret Side Constraint）上AO超越全部白盒基线（如Taboo达21%对最佳基线4%，SSC 59%对52%）；在涌现错位模型差异审计上与ADL基线持平（均2/5）；PersonaQA开放式评测中开源模型准确率从约5%提升至约14%，Claude达35%。消融表明训练数据多样性和数量均带来一致提升，12个组合中10个在完整混合数据下最佳。

**阅读价值：**为模型安全审计提供一种无需任务特定脚手架的激活解释方法：训练好的AO可直接通过提取激活加自然语言提问检测隐藏目标、微调引入的错位倾向或隐藏知识；报告的训练数据构建方法、注入机制细节（加法式范数匹配、层1注入）和消融结论可直接用于复现或改进类似的激活口头化训练。

**证据与限制：**AO是黑盒式问答接口，不提供机制层面的可验证解释；模型缺乏校准，低置信时也常给出答案；评测集中于构造性的审计游戏基准（窄域微调、单一隐藏行为），对真实后训练系统的适用性未验证；PersonaQA上开源模型绝对准确率仍低，且该任务的理论上限不明确；SAE特征训练数据未纳入最终混合，结果为混合性质；幻觉检测的初步实验为轶事性质且简单提示基线表现相当。

[原文](https://arxiv.org/pdf/2512.15674)
