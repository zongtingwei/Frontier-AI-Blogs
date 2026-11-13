---
article_id: e8fe003d60c979b4b5ef
source_content_hash: 99b4b30bce8d701e85d15fe3d54748f1eaf679ec888b81e46ad2803e94bcce18
generated_at: '2026-11-13T15:07:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 99b4b30bce8d701e85d1
source_anchor: 4o image generation is an autoregressive model natively embedded within
  ChatGPT
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:07:56+00:00'
  source_content_hash: 99b4b30bce8d701e85d15fe3d54748f1eaf679ec888b81e46ad2803e94bcce18
---

# GPT-4o System Card增补：4o原生图像生成的安全评估报告

报告介绍嵌入GPT-4o架构的自回归图像生成功能（区别于扩散模型DALL·E），其新能力包括图像到图像转换、照片级真实感和遵循详细指令并渲染文字，同时带来新的风险。安全栈分三层：聊天模型拒绝、提示词拦截（文本/图像分类器）与输出拦截（含CSAM分类器和定制训练的多模态推理监控器），并为疑似未满18岁用户增加额外防护。评估采用外部人工红队、自动红队和真实场景离线测试，在外部红队数据上，系统缓解加聊天模型拒绝的not_unsafe为0.971、not_overrefuse为0.856；真实场景下分别为0.932和0.993。儿童安全方面，上线时不允许编辑写实质感儿童的上传图像，基于Thorn Safer进行已知CSAM哈希匹配并上报NCMEC；写实质感人物分类器在约4000张图像的数据集上，对写实质感儿童的precision为0.80、recall为0.97。其他政策包括拒绝在世艺术家风格的生成请求、成年公众人物生成放行但保留多个类别的拦截并提供退出机制。偏差评估显示4o在性别、种族、肤色的多样性和Shannon熵上均优于DALL·E 3（如个体性别分布男性从86%降至79%），但输出仍偏向男性和白人、浅肤色，需继续改进。出处方案包括所有资产附带C2PA元数据和内部溯源工具。

**阅读价值：**可用于了解OpenAI当时对原生图像生成功能的分层安全缓解设计、红队评测指标（not_unsafe/not_overrefuse）的具体数值、儿童保护分类器性能，以及艺术家风格、公众人物、偏见等政策边界的官方依据；研究AI图像生成安全评估方法时可作为评测框架和指标设计的参考。

**证据与限制：**数据为OpenAI自报的发布时评估结果，红队样本量有限（如非法活动指令仅25条人工样本），not_unsafe与not_overrefuse存在权衡（加入聊天模型拒绝后过度拒绝率上升）。偏差评测基于特定提示集和分类器标注，报告明确表示不假设存在唯一理想的属性平衡。政策（如儿童图像编辑、在世艺术家风格、公众人物）均为上线时快照，作者声明将随使用情况迭代调整，不代表长期不变。

[原文](https://cdn.openai.com/11998be9-5319-4302-bfbf-1167e093f1fb/Native_Image_Generation_System_Card.pdf)
