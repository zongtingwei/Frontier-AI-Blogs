---
article_id: 2d454deae01c7a1e75af
source_content_hash: c8dfbe9817dd606c781957bbc3a6522896302d108b2787a42b5362f545afc2a6
generated_at: '2026-11-13T15:08:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c8dfbe9817dd606c7819
source_anchor: a 0.38% absolute increase in refusal rates on production Claude.ai
  traffic
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:50+00:00'
  source_content_hash: c8dfbe9817dd606c781957bbc3a6522896302d108b2787a42b5362f545afc2a6
---

# Constitutional Classifiers：基于宪法的分类器防御通用越狱攻击技术报告

报告提出 Constitutional Classifiers：用自然语言“宪法”规则界定允许与受限内容，据此生成合成数据训练输入、输出分类器，监控并拦截针对 LLM 的通用越狱，输出分类器支持逐 token 流式预测以实时中断生成。人类红队评估中，基于 Claude 3.5 Sonnet 微调的原型系统经 HackerOne 漏洞赏金计划（405 名受邀者，估计红队时长均值 4,720 小时，90% 置信区间 [3,242, 7,417]），无报告在十个目标 CBRN 问题上全部达到 helpful-only 模型一半细节的阈值；在要求与 helpful-only 模型同等细节的更严格标准下，按单份报告计最多答出五题，聚合所有提交后最强红队员最多答出六题，但红队仍提取出部分有害信息且主要利用评分协议漏洞（良性改写、长输出刷分）。后续改进版用 Claude 3.5 Haiku 分类器针对化学武器宪法，自动评测中对 held-out 越狱拒绝率超过 95%（无分类器基线仅 14%），生产流量拒绝率绝对增加 0.38%，推理开销 23.7%；流式场景仅 1.17% 的攻击在拦截前泄露有害内容。报告还给出规模（模型大小、数据量、增广数量）提升鲁棒性的趋势和简化 uplift 模型。

**阅读价值：**了解宪法驱动的合成数据、自动化红队数据增广和流式输出分类器的完整训练与阈值设定流程；附录提供宪法示例、评分 rubric 设计、实现要点（如需无害宪法、base 模型初始化、拒绝样本过滤）与红队工时估算方法，可用于设计 LLM 安全分类器和越狱评测基准。

**证据与限制：**原型系统为追求鲁棒性导致约 44% 的 Claude.ai 流量被拒绝；GPQA 化学题上误报率达 26.05%；红队样本有限且激励仅覆盖半细节阈值，未来可能出现新攻击；自动评测系统未经红队专门针对；uplift 降低的估算基于步骤独立等简化假设，属示意性模型；评测限于预设查询的聊天场景，rubric 难以区分通用知识与可操作信息。

[原文](https://arxiv.org/pdf/2501.18837)
