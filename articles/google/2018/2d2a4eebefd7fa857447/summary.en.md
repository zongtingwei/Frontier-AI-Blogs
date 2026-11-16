---
article_id: 2d2a4eebefd7fa857447
source_content_hash: 48cb73e7a5aeb38127f149400095e6a8d13e81dab0af7450064ab71703ffe154
source_summary_hash: 09908233bfac535adbe0a56efbcca526837adc003e0aa0db4265c356ed0897df
generated_at: '2026-11-16T11:12:33+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Our agent navigates in visually diverse environments, without having
  access to the map of the environment
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:33+00:00'
  input_hash: af0a3aa55c54fba0386cf33fd088a593559ac0b3f962a7f51f4f2c275fa1d433
---

# Learning to Navigate Cities Without a Map

The study uses first-person Google Street View photographs and deep reinforcement learning to train an agent to navigate city-scale environments in London, Paris, and New York using visual pixels and target latitude-longitude coordinates, without access to a map or GPS localization. Its network combines a convolutional vision module, a city-specific recurrent module that memorizes the environment and represents current and goal locations, and a reusable navigation-policy module. For transfer, the vision and policy networks are frozen while only a new city-specific pathway is trained, preserving previously learned knowledge.

## Practical use

The modular design offers a concrete reference for visual navigation, transfer across environments, and retaining prior knowledge without explicit mapping.

## Evidence and limitations

The work concerns navigation rather than driving, uses no traffic information or vehicle-control model, and does not demonstrate real-world robot deployment. The blog gives no quantitative success rates, and Street View actions are limited to rotating and moving to the next panorama.

[Source](https://deepmind.google/blog/learning-to-navigate-in-cities-without-a-map)
