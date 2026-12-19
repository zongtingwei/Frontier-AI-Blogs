---
article_id: aeb1b614027bf440b64c
source_content_hash: 989efb42298da5284374cdfadb1deab3bd2c947e7592bf6c6a378f095085b869
generated_at: '2026-12-19T06:29:42+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 989efb42298da5284374
source_anchor: Once you've typed them in the form, the browser fills them in on the
  page.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:42+00:00'
  source_content_hash: 989efb42298da5284374cdfadb1deab3bd2c947e7592bf6c6a378f095085b869
  reading_scope: full_text
---

# Claude 浏览器支持用安全表单输入 PIN 和 API 密钥

博客介绍，在 Claude Cowork 内置浏览器、Claude in Chrome 或云端浏览器中，用户可把 PIN 和 API 密钥输入安全表单，而非粘贴到聊天中；输入后由浏览器填写到网页。该功能当时在 Pro、Max、Ultra 及符合条件的 Team、Enterprise 计划上逐步推出，Team 和 Enterprise 计划不包含云端浏览器。

**阅读价值：**为需要在浏览器自动化中提供敏感凭据的用户指明安全表单入口及适用产品和订阅范围，减少把密钥直接粘贴进聊天的需要。

**证据与限制：**公告未说明表单加密、存储方式、支持的网站或其他敏感字段；云端浏览器不适用于 Team 和 Enterprise 计划，且发布时为逐步推出。

[原文](https://claude.com/changelog/secure-form-pins-and-api-keys)
