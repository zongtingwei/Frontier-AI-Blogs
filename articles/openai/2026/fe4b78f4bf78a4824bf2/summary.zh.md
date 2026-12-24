---
article_id: fe4b78f4bf78a4824bf2
source_content_hash: cf5cef6fce58f1ffd39564768539daf7e24046854017fbce22d934a4dfe389db
generated_at: '2026-12-24T02:29:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cf5cef6fce58f1ffd395
source_anchor: We use two classifiers to block policy violations.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-24T02:29:41+00:00'
  source_content_hash: cf5cef6fce58f1ffd39564768539daf7e24046854017fbce22d934a4dfe389db
  reading_scope: full_text
---

# Sound 系统卡：ChatGPT 与 Codex 的文本生成音频模型安全报告

报告介绍 OpenAI 的 Sound 模型，根据文本提示生成音效、环境声、器乐音乐和语音，供 ChatGPT 与 Codex 付费计划（Go 及以上）使用。该模型从文本生成新音频，不支持编辑已有录音，语音部分需用户提供脚本，可自定义音色、音效和控制时间点。训练数据包括第三方合作音乐数据、人类训练员提供或生成的信息及公开网络数据，并经过滤以降低个人信息。安全方面报告区分三类违规：违规台词内容、通过语气和节奏传递的违规含义、以及仅凭音效或非语言声音呈现的暴力或性内容。安全栈包含输入筛查（生成前检查用户请求）和输出筛查（交付前检查生成音频）两个分类器。基于合成请求构建的评测集显示，整体在任一阶段拦截率为98.7%，输入拦截95.4%、输出拦截87.6%；组合拦截率最低的是自残（96.3%）和性内容（96.6%），漏检主要是较低严重度的语气类违规，如性暗示但非露骨的语音。溯源方面使用 Google DeepMind 的 SynthID 在每段音频嵌入不可感知水印，可通过 OpenAI 公开验证工具检测，但在极短片段或与其他声音混音时水印可能更难检测。

**阅读价值：**了解音频生成模型的安全风险分类方式（台词、语气、音效三类违规）与双层筛查架构的量化评测结果，可作为音频类生成产品安全评估和拦截系统设计的参考；水印溯源部分说明验证工具的适用与局限。

**证据与限制：**评测集来自合成请求和既有语音安全评估改编，报告自述可能不反映典型使用场景；拦截率为官方自报数据，未公开测试集规模和样本构成；水印在短片段或混音场景下检测可靠性有限。

[原文](https://deploymentsafety.openai.com/sound/sound.pdf)
