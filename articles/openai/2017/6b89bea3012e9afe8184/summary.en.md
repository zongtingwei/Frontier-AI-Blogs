---
article_id: 6b89bea3012e9afe8184
source_content_hash: 741e79e343833455d173ddaf47ac207e96d6de288678aec5be7648a7179be6fd
source_summary_hash: 281ca3bfbe57a5c9e5a9ce71e8cea0f4536b36345fb1d9dd418a81363916b82a
generated_at: '2026-11-13T10:51:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: By training on pairs we’re able to create policies that quickly adapt
  to previously unseen environments
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: e5ede162b494c5c3b511b83991c4c5eb04555702a6484044af034838f7e435ad
---

# Meta-learning for wrestling

The article extends MAML's optimization objective from single environments to pairs of environments, letting policies adapt continually through parameter updates using rewards from a few interactions in a new environment. The study compares fixed and adaptable policies in multi-round wrestling among four-, six-, and eight-legged simulated robots, reporting that adaptable policies quickly defeat stronger non-meta-learning opponents and can adapt to partial limb malfunction. The MuJoCo environments and trained policies from the experiments were also released.

## Practical use

It serves as a research reference for online adaptation in multi-agent competition and for adjusting robot policies after changes to the robot's own body.

## Evidence and limitations

The results come from simulated wrestling and simulated body failures; the article notes new environments must not deviate too much from existing ones, and adaptation on physical robots or arbitrary distribution shifts is not demonstrated.

[Source](https://openai.com/index/meta-learning-for-wrestling)
