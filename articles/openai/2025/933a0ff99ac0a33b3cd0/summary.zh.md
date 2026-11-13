---
article_id: 933a0ff99ac0a33b3cd0
source_content_hash: c1c96deb9c7f7e52be3113efe7c45e29bc233ff824da54ef96cfdbe9cbb9332a
generated_at: '2026-11-13T15:08:27+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c1c96deb9c7f7e52be31
source_anchor: 'we propose

  a dynamic policy allowing only URLs previously visited by an independent

  search index'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:27+00:00'
  source_content_hash: c1c96deb9c7f7e52be3113efe7c45e29bc233ff824da54ef96cfdbe9cbb9332a
---

# 防止语言模型代理基于URL的数据外泄：ChatGPT Agents缓解机制技术报告

报告针对提示注入诱导代理访问含用户敏感数据的URL（如https://www.badwebsite.com/?data=...）造成数据外泄的问题，形式化了威胁模型：攻击者只能通过提示注入影响代理的资源检索（GET请求），不能控制请求头或请求体。初期方案采用人工维护的域名白名单，但仅覆盖约10%用户实际访问的URL，且开放重定向（如google.com上的开放重定向）可绕过防护。现行方案改为动态白名单：基于OpenAI无用户数据访问权限的搜索爬虫已索引的URL进行精确匹配（经URL规范化处理），凡爬虫访问过的URL不含用户信息，可视为安全。报告称超过80%的用户访问URL最终可被该索引覆盖。报告列举了2024年1月的对话数据外泄、WebPilot跨插件攻击、Writer.com间接提示注入等已知案例。报告同时描述了'keyboard attack'等理论绕过方式：攻击者预爬取大量编码个人数据的URL，但实施难度大。该机制只保证资源加载不外泄用户数据，不保证资源内容本身安全（如不含提示注入）。

**阅读价值：**展示了一种可将启发式精确率/召回率权衡替换为基于明确安全假设的URL级强制防护的具体方案，含威胁模型定义、URL规范化处理细节、真实攻击案例分析及动态白名单相比静态域名白名单的量化改进（约10%提升至80%以上URL覆盖率），可供设计代理安全防护、评估提示注入外泄风险参考。

**证据与限制：**安全保证仅限于URL级数据外泄防护，不含资源内容安全；含会话信息的URL无法被索引覆盖；keyboard attack等绕过方式理论上可行；报告属于OpenAI内部分析与自报覆盖率，未见独立验证；防护需持续监控以应对新型攻击手段，报告自认这是补偿性控制而非已解决问题。

[原文](https://cdn.openai.com/pdf/dd8e7875-e606-42b4-80a1-f824e4e11cf4/prevent-url-data-exfil.pdf)
