---
article_id: e46db7871684a2426ab8
source_content_hash: 4abcd570e34fddb42019472b0291a96175a52563d1a44c30d70186ab417fedbd
generated_at: '2026-11-16T11:20:16+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 4abcd570e34fddb42019
source_anchor: Move Mirror takes the input from your camera feed and maps it
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:20:16+00:00'
  source_content_hash: 4abcd570e34fddb42019472b0291a96175a52563d1a44c30d70186ab417fedbd
  reading_scope: full_text
---

# Move Mirror 用姿态估计匹配八万张图片

Move Mirror 是浏览器中的 AI 实验，通过摄像头实时识别用户动作，从八万张以上的人物图片中寻找相似姿态，并可生成 GIF 分享。它使用 PoseNet 定位身体关键关节，由 TensorFlow.js 在设备端运行；博客称姿态估计直接在浏览器完成，图像不会存储或发送至服务器。

**阅读价值：**说明了 PoseNet、浏览器端推理和姿态图片检索如何组合成互动应用，也为开发者提供了当时可查阅的实现文章。

**证据与限制：**需要电脑和摄像头；博客未提供匹配准确率、延迟或不同人群上的测试，介绍的是当时实验，不能据此确认链接或功能现今仍可用。

[原文](https://blog.google/innovation-and-ai/products/move-mirror-you-move-and-80000-images-move-you)
