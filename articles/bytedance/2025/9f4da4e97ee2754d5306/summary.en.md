---
article_id: 9f4da4e97ee2754d5306
source_content_hash: 432fc7350e47a4b0ed987fa60ac5b224954ba12e19514ef7be6aa4beaa77c04a
source_summary_hash: 57adbde5f2d9e073d5d5d7b2d7522f5cb4fd4b13bb31a31e4e755eebf22a42ed
generated_at: '2026-11-16T13:05:12+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: GR-RL 发布：突破 VLA 精细操作瓶颈，首次实现真机强化学习穿鞋带
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:05:12+00:00'
  input_hash: cd08a644c6c6fe320fc6e0bd876e04e32cffae93db1f55ea3ba50cbe4e9b1bf1
---

# GR-RL Improves VLA Shoelace Manipulation Through Real-World Reinforcement Learning

ByteDance Seed introduced GR-RL, a VLA training framework combining offline data filtering, mirror augmentation, and online real-world reinforcement learning for continuously lacing an entire shoe. On the ByteMini-v2 robot, the blog reports a 45.7% success rate for the GR-3 imitation-learning baseline, 61.6% after data filtering, 72.7% after augmentation, and 83.3% after about 150 real-world trajectories of online exploration. The model also showed retry behavior after mistakes and adjusted difficult placements before continuing.

## Practical use

Useful as a case study for high-precision, long-horizon manipulation of flexible objects, including Critic-based value filtering, counterfactual failure samples, latent-space exploration, and a dual-buffer strategy.

## Evidence and limitations

The success rates and “first” claims come from the official blog. The experiment concerns one shoelace task on ByteMini-v2 with specific observations and rewards, so it does not establish transfer to other robots or tasks. The article also reports behavior drift, sparse noisy rewards, and credit-assignment difficulties; the result is not evidence of general capability or clinical benefit.

[Source](https://seed.bytedance.com/zh/blog/gr-rl-%E5%8F%91%E5%B8%83-%E7%AA%81%E7%A0%B4-vla-%E7%B2%BE%E7%BB%86%E6%93%8D%E4%BD%9C%E7%93%B6%E9%A2%88-%E9%A6%96%E6%AC%A1%E5%AE%9E%E7%8E%B0%E7%9C%9F%E6%9C%BA%E5%BC%BA%E5%8C%96%E5%AD%A6%E4%B9%A0%E7%A9%BF%E9%9E%8B%E5%B8%A6)
