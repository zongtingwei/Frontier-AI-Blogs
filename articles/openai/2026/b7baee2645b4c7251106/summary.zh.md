---
article_id: b7baee2645b4c7251106
source_content_hash: 768d31acf167611bcb468db6848b6bab156a0d5cfd4c20f6f10bcd84369e032e
generated_at: '2026-12-15T03:53:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 768d31acf167611bcb46
source_anchor: Astra sent me a link to the playable workshop 28 minutes after my first
  prompt
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:53:09+00:00'
  source_content_hash: 768d31acf167611bcb468db6848b6bab156a0d5cfd4c20f6f10bcd84369e032e
  reading_scope: full_text
---

# 用 GPT-6.3 Astra 从零构建浏览器照片级真实感游戏 Afterlight

作者让 GPT-6.3 Astra 从原理实现全局光照，构建了一个可 walked 浏览器游戏 Afterlight（废弃泳池场景）。Astra 采用 Three.js 加 WebGL 渲染，编写 C++ 路径追踪器预计算光照（原始泳池平均每个 lightmap 像素 768 采样、最多 5 次反弹），并写 GLSL 着色器实现积水反射和手电筒单次反弹近似。首个可玩场景在 Persistent 模式下 28 分钟内交付，作者通过截图反馈迭代修复 z-fighting 等问题。

**阅读价值：**展示在 Codex Persistent 模式下用自然语言提示驱动模型编写完整渲染引擎的工作流，包括光照烘焙、反射探针、平面反射等混合方案；文中给出可直接改编的起始提示词和用截图定位 bug 的调试方法。

**证据与限制：**博客为作者个人体验与官方开发者网站发布，效率数据（28 分钟、41 分钟烘焙）来自作者对话记录，属自报结果；场景为静态日光设计，需重烘焙才能改太阳角度或墙体；游戏效果因硬件和浏览器而异，文中图片为标准动态范围。

[原文](https://developers.openai.com/blog/building-afterlight-with-astra)
