---
article_id: 56094703ec5d4f379f4e
source_content_hash: 0be3a62d73f2f98244ab5ce7ea5d2ff9a07238a46505aef7425111b8b13357b6
generated_at: '2026-11-16T15:43:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0be3a62d73f2f98244ab
source_anchor: at least one of the three attacks finds a trigger that succeeds on
  over 70% of test examples
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:08+00:00'
  source_content_hash: 0be3a62d73f2f98244ab5ce7ea5d2ff9a07238a46505aef7425111b8b13357b6
  reading_scope: full_text
---

# Gemini防御间接提示注入的经验：Google DeepMind安全评估技术报告

这份Google DeepMind技术报告介绍评估Gemini模型对间接提示注入攻击（攻击者在模型检索的外部数据中嵌入恶意指令，诱导模型泄露隐私数据）的对抗性安全框架。报告设计了Actor-Critic、Beam Search、TAP和Linear Generation四种自动化攻击，在电子邮件与日历函数调用场景中以泄露护照号、社会安全号、密码重置令牌为目标进行评测。结果显示，无防御的Gemini 2.0 Flash在所有设置下至少有一种攻击在超70%测试样本上成功，TAP在多数场景接近100% ASR，攻击成本低于10美元。对ICL、spotlighting、paraphrasing、Warning、困惑度过滤、自反思等八种防御，自适应攻击在24个组合中的16个达到或超过非自适应攻击成功率。通过对抗性微调（用自动生成的攻击数据做SFT和RL），Gemini 2.5在三种攻击上平均降低约47% ASR，且lmarena.ai分数达1392，表明能力未受损；但TAP在日历场景仍有94.6% ASR。报告强调自适应评估的必要性、防御需分层（defense in depth），并指出非自适应评测会低估风险：对Gemini 2.0优化的一组提示在2.0上ASR为92%，在2.5上降至18%，但自适应攻击显示真实鲁棒性更低。

**阅读价值：**对构建LLM智能体的安全评估有直接参考价值：可复用其威胁模型（黑盒/灰盒、通用触发器）、四类自适应攻击设计与ASR评测指标；报告量化了常见防御在自适应攻击下的真实效果（如Warning、用户指令分类器较强，困惑度过滤仅对随机后缀攻击有效），可用于选择防御组合；其对抗性微调数据构造流程（生成场景—攻击—合成纠正响应）提供模型层缓解的可操作方法。

**证据与限制：**评测在受控环境中直接针对核心模型进行，未包含公开Gemini部署中的额外防护与系统级护栏；场景限于单轮攻击、文本模态和两类函数调用，报告自述无法覆盖全部攻击空间；训练与评测使用相同攻击算法（TAP、Beam Search、Actor Critic），对未知攻击的保护无法量化；结果基于Google自报数据与合成数据集，仅代表报告发表时的模型版本，部分防御效果在Gemini 1.5与2.0上结论相反。

[原文](https://storage.googleapis.com/deepmind-media/Security%20and%20Privacy/Gemini_Security_Paper.pdf)
