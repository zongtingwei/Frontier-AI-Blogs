---
article_id: afb3f994b65f5b7d43a7
source_content_hash: fb63fd18c82f970804011a4f5848aaed53c8f0d8885d48f69d6258b657628dc1
source_summary_hash: fbdad8e663db32f486a692f9b2cd92848d65195a267e11a0ad5462d046bc0563
generated_at: '2026-12-18T02:48:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: trained entirely in simulation and transfers its knowledge to reality
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:50+00:00'
  input_hash: c6456f2ccf38346f8c62a2da1782118090cd355d9a60784e906fb95529e8a806
---

# Learning Dexterity: Training a Shadow Dexterous Hand to Rotate Objects via Domain Randomization

OpenAI's blog describes Dactyl, a system using the 24-DOF Shadow Dexterous Hand trained in MuJoCo simulation with domain randomization and large-scale PPO (Rapid, 6144 CPU cores plus 8 GPUs, collecting about 100 years of simulated experience in 50 hours) to rotate a block or prism to a target orientation, transferring directly to a real robot without fine-tuning. The control network uses an LSTM to memorize environment dynamics, while a vision network estimates object pose from three RGB cameras with a CNN. The randomized policy trained purely in simulation achieved up to 50 successes (median 13) on real pose-tracking tasks, up to 46 (median 11.5) with vision-estimated poses, versus a maximum of 6 for the non-randomized policy.

## Practical use

Serves as a practical reference case for sim-to-real transfer and domain randomization, showing physical accuracy in simulation is not required for real-world manipulation. The 'surprising findings' section (tactile sensors unnecessary, randomization on a block generalized to an octagonal prism but not a sphere, systems engineering as important as algorithms, no gains from shorter reaction latency or real data) offers direct lessons for designing robot learning experiments.

## Evidence and limitations

The blog is OpenAI's official report at the time, tested on only a few objects (block, octagonal prism, sphere), with success counts based on their specific experimental setup. Generalization to unseen object categories was not systematically verified—the sphere task, whose rolling behavior randomization did not cover, performed poorly—and the system and results reflect the state of the art at that time.

[Source](https://openai.com/index/learning-dexterity)
