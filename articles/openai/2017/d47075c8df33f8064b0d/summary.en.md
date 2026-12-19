---
article_id: d47075c8df33f8064b0d
source_content_hash: 9def196eb3806153a8346c1f7c96142510e6fafbeae85d36cab5a56712a8657d
source_summary_hash: 404fbb673af6cd0e16608e54ea62e69f6c1ec31bf3afed17dd05628f46625a4b
generated_at: '2026-12-19T06:35:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Roboschool provides new OpenAI Gym environments for controlling robots
  in simulation
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:22+00:00'
  input_hash: 8a56d8ab76b99fb57222fcf66a9e07295bdd4a60a201e3387de90c26ceaf4ae2
---

# Roboschool

Roboschool is an open-source robotics simulation software integrated with OpenAI Gym, built on the Bullet physics engine, avoiding MuJoCo's paid license restrictions. At release it offered twelve environments: eight free alternatives to MuJoCo environments adjusted to be more realistic, harder Humanoid variants (HumanoidFlagrun, HumanoidFlagrunHarder), and multiplayer Pong. It supports training multiple agents in the same environment, includes an agent_zoo folder with trained policies, and a demo_race script.

## Practical use

Readers can reproduce and extend robotics control experiments from Gym without a paid license, using the officially provided trained policies and racing demo scripts, and reference the analysis of policy oscillation issues in multi-agent adversarial training.

## Evidence and limitations

Content reflects the product state at release (officially reported); some experimental environments, such as multiplayer Pong, worked poorly for simultaneous training, with neither agent's policy learning anything useful after hours of training.

[Source](https://openai.com/index/roboschool)
