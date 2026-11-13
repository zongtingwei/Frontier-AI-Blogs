# Hindsight Experience Replay

Source: https://openai.com/index/hindsight-experience-replay

![Hindsight Experience Replay](https://images.ctfassets.net/kftzwdyauwt9/df5dd60b-0c2a-443b-232851294f7d/6b856b0e318c4483fe222a0a24b05803/hindsight-experience-replay.png?w=3840&q=90&fm=webp)

## Abstract

Dealing with sparse rewards is one of the biggest challenges in Reinforcement Learning (RL). We present a novel technique called Hindsight Experience Replay which allows sample-efficient learning from rewards which are sparse and binary and therefore avoid the need for complicated reward engineering. It can be combined with an arbitrary off-policy RL algorithm and may be seen as a form of implicit curriculum.

We demonstrate our approach on the task of manipulating objects with a robotic arm. In particular, we run experiments on three different tasks: pushing, sliding, and pick-and-place, in each case using only binary rewards indicating whether or not the task is completed. Our ablation studies show that Hindsight Experience Replay is a crucial ingredient which makes training possible in these challenging environments. We show that our policies trained on a physics simulation can be deployed on a physical robot and successfully complete the task.

## Authors

## Related articles

[View all](https://openai.com/news/)
