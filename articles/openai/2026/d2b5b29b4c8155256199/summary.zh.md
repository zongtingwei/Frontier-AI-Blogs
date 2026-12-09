---
article_id: d2b5b29b4c8155256199
source_content_hash: 91dc0cf3205f8c3b17e515852671e9211dbea88371e821257962cab3d372747a
generated_at: '2026-12-09T00:49:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 91dc0cf3205f8c3b17e5
source_anchor: adds an invisible statistical signal to the model’s word choices
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:49:01+00:00'
  source_content_hash: 91dc0cf3205f8c3b17e515852671e9211dbea88371e821257962cab3d372747a
  reading_scope: full_text
---

# OpenAI 应对欧盟 AI 法案的文本水印方案 textGrain

博客介绍 OpenAI 为符合欧盟 AI 法案对生成文本可机器识别的要求而推出的 textGrain 文本水印：通过在模型选词中嵌入不可见统计信号，由检测器判断文本是否含 OpenAI 水印。官方采取分阶段方案：API 客户可自主选择启用水印，欧盟范围内 ChatGPT 和 Codex 的合格文本输出逐步加入水印，检测器初期仅向获批研究人员和专家机构开放。评测显示水印对模型能力影响很小，但检测可靠性有限。

**阅读价值：**了解文本水印技术的实际能力边界：官方给出具体数据（目标误报率1%时，200词元段落检出约80%、400词元约95%，数学类文本明显更低；替换10%同义词使检出率从约92%降至66%，替换25%降至17%），可用于评估水印检测结果的可靠性与适用场景。

**证据与限制：**文本水印是早期技术，检测存在假阳性与假阴性：短文本、数学等用词受限内容难以检测，改写、翻译会削弱信号。水印不能衡量人类贡献、不能确立所有权或责任、不能识别用户、不能验证内容真伪，未检出水印也不能证明为人类创作。检测器初期不对公众开放，评测数据基于 ELI5 数据集与官方自报结果。

[原文](https://openai.com/index/eu-text-provenance)
