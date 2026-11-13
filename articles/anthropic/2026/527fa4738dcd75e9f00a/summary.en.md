---
article_id: 527fa4738dcd75e9f00a
source_content_hash: 30ccbc4eb284b450e659a54343ed84ade62f7c6c45e522f62a067595e3cc0032
source_summary_hash: 83d21e9edc8c78e7655f1739b3c56a337ba310826da46156b52ac247eb32f99c
generated_at: '2026-11-13T10:47:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: When they must drive the joints themselves they mostly fail.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:18+00:00'
  input_hash: ce5b209191c55e68b9f8cfd47d0f01eca85264a73a9484009456677e6101488d
---

# Claude plays robotics

The research compares multiple models on classic control, robot locomotion, and robotic arm manipulation, covering direct action, writing controllers, training reinforcement learning policies, and supervising pretrained policies. Newer models improve overall, but capability depends heavily on robot embodiment and interface: low-level manipulation full success rates were only 0–5.5%, improving markedly with pretrained policies or directional tools. On standard arm tasks, language-model supervision still underperformed policies running alone, though some new tasks showed gains.

## Practical use

Provides a reference for robotics evaluation and system design: control interfaces, perception aids, pretrained policies, and latency conditions should be included in assessments, rather than inferring whole-system capability from bare model performance.

## Evidence and limitations

Most results come from simulation, with some control experiments pausing the simulator to exclude inference latency and thus not equivalent to real-time control; real Go2 trials were limited, and spatial memory, long-horizon planning, and stable execution remain clear weaknesses.

[Source](https://www.anthropic.com/research/claude-plays-robotics)
