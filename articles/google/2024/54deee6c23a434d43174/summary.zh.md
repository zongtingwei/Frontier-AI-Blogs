---
article_id: 54deee6c23a434d43174
source_content_hash: b7ed106edd09eca3f97c53124f72e8dfb27aaa98bf178ffb78fe60ee7f11d293
generated_at: '2026-11-16T11:14:09+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: b7ed106edd09eca3f97c
source_anchor: Your device connects to the internet and sends your request to servers
  elsewhere, which perform the task
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:14:09+00:00'
  source_content_hash: b7ed106edd09eca3f97c53124f72e8dfb27aaa98bf178ffb78fe60ee7f11d293
  reading_scope: full_text
---

# 什么是端侧处理：原理、优势与云端取舍

Google 工程师 Trystan Upstill 解释，端侧处理由设备 SoC 上的 CPU、GPU、TPU、内存等协作完成，无需把任务交给远端服务器；云端处理则联网发送请求并接收结果。将云端大模型缩小、提效后可运行于本地系统，Pixel 8 Pro 已于 2023 年 12 月使用 Gemini Nano，Pixel 9 Pro 则依靠 Tensor G4。端侧适合明确任务，可降低延迟、离线运行并供应用免费调用 LLM；云端仍适合全网搜索及 Drive、Gmail 等海量数据。

**阅读价值：**帮助判断拍照、翻译、无障碍描述等功能为何可在本地运行，并按任务规模、联网需求、时延和模型能力选择端侧或云端方案。

**证据与限制：**内容是 Google 员工访谈而非性能评测，没有统一的速度或能耗数据。端侧并非必然更好，其能力受模型和芯片限制；云端可使用更强模型和更大规模数据。

[原文](https://blog.google/innovation-and-ai/products/on-device-processing)
