# 3月20日 ChatGPT 故障：聊天记录与部分 Plus 用户支付信息泄露事件说明

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-03-24

博客介绍，3月20日 ChatGPT 因开源库 redis-py 在 Asyncio 环境下连接被取消后残留数据的 bug 而下线，部分活跃用户可能看到他人聊天标题或新会话首条消息。同一 bug 还可能使特定9小时窗口（太平洋时间凌晨1点至10点）内活跃的1.2% ChatGPT Plus 订阅者的姓名、邮箱、支付地址、卡类型、卡号后四位及有效期被他人看到，完整卡号未泄露。官方已修补 bug、恢复服务与历史功能，并通知受影响用户。

### 用途

了解该事件的具体成因、受影响范围判断条件（如需在指定时间窗口打开订阅确认邮件或点击 Manage my subscription）、以及 OpenAI 采取的修复与加固措施，可作同类 Redis Cluster 缓存串数据问题的排查参考。

### 证据与限制

官方认为实际数据被泄露的用户数极少，且3月20日之前是否也有类似情况未获确认；泄露可能性仅针对特定时间窗口内活跃的 Plus 用户，非全体用户。

[原文](https://openai.com/index/march-20-chatgpt-outage)
