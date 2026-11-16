---
article_id: bd71c4b90a72f4029f27
source_content_hash: 9b7a8fb72f7ffe65d13fa76e8719699778eecfacce6fd795045a0eebb0f153d0
source_summary_hash: 5678ced46bb2d673903242c4414dfa31d7d717bca7e7349d436cbda774089e5f
generated_at: '2026-11-16T11:11:54+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: we’ve demonstrated an average 4% bitrate reduction across a large,
  diverse set of videos
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:54+00:00'
  input_hash: 363fece96ce0382a8a2886d4a565186d9640603ad429a2cd7652eeaf06390dda
---

# MuZero Applied to Bitrate Control for YouTube Video Compression

DeepMind and YouTube applied MuZero to the open-source VP9 codec libvpx. MuZero-RC replaced the default rate-control mechanism and selected the quantisation parameter QP frame by frame to reduce bitrate at similar quality. A self-competition mechanism compared current and historical performance, converting complex compression objectives into a WIN/LOSS signal to accommodate variation in video content and quality; after deployment on part of YouTube's live traffic, the official report states an average 4% bitrate reduction across a large, diverse video set.

## Practical use

It offers a practical example of reinforcement learning for sequential codec decisions, including generalization across videos, quality and bitrate constraints, and conversion of multiple objectives into an optimizable signal.

## Evidence and limitations

The findings come from an officially described preprint and partial live deployment, and 4% is an average for a particular video set. Only QP selection was replaced; the work does not show automatic handling of every encoding decision or generalization to other real-world systems.

[Source](https://deepmind.google/blog/muzeros-first-step-from-research-into-the-real-world)
