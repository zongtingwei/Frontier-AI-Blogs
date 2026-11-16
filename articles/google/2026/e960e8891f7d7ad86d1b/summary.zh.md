---
article_id: e960e8891f7d7ad86d1b
source_content_hash: 3c8b073deffc38005cb95875d94cd51f460b36419b31b5a8fc131fa9c2669afc
generated_at: '2026-11-16T07:27:49+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: 3c8b073deffc38005cb9
source_anchor: Genie 4 is our first real-time world model to generate audio natively.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:27:49+00:00'
  source_content_hash: 3c8b073deffc38005cb95875d94cd51f460b36419b31b5a8fc131fa9c2669afc
  reading_scope: full_text
---

# Genie 4：结合 Gemini 推理的实时多模态世界模拟

博客介绍了当时向受信任测试者开放研究预览的 Genie 4，可同步生成画面、环境声与互动对话，并通过自然语言实时修改场景。Gemini 3.8 Flash 负责观察画面、拆解目标、检查步骤并调整计划；演示还展示了 Gemini 4 Argon 与 Genie 4 配合，模拟 Apptronik 的 Apollo 人形机器人下跳棋。测试者正在探索影视预演、历史场景呈现、游戏原型及企业场景生成，博客将推理与像素模拟结合的混合世界模型列为未来方向。

**阅读价值：**可为影视团队实时调整镜头、对白和动作，以及游戏团队在编写引擎代码前探索交互原型提供参考；机器人研究者可参考其目标拆解与场景动态引导方式。

**证据与限制：**信息来自官方演示与测试者反馈，未提供定量基准或真实机器人任务成功率；下跳棋案例属于模拟，不能视为实体机器人验证。模型仍处于早期阶段，长时运行、复杂编辑和场景移动可能导致视觉细节及物体持续存在的一致性下降，复杂物理、音频准确性、文字可读性和空间准确性仍有限。

[原文](https://deepmind.google/blog/genie-4-a-new-generation-of-world-simulation)
