# Asymmetric actor critic for image-based robot learning

Source: https://openai.com/index/asymmetric-actor-critic-for-image-based-robot-learning

![Asymmetric Actor Critic For Image Based Robot Learning](https://images.ctfassets.net/kftzwdyauwt9/c9603185-d85f-4fa4-08f7d3f577d5/a919014ef3188ed743c9b0e4de8c55bd/image-61.webp?w=3840&q=90&fm=webp)

## Abstract

Deep reinforcement learning (RL) has proven a powerful technique in many sequential decision making domains. However, Robotics poses many challenges for RL, most notably training on a physical system can be expensive and dangerous, which has sparked significant interest in learning control policies using a physics simulator. While several recent works have shown promising results in transferring policies trained in simulation to the real world, they often do not fully utilize the advantage of working with a simulator. In this work, we exploit the full state observability in the simulator to train better policies which take as input only partial observations (RGBD images). We do this by employing an actor-critic training algorithm in which the critic is trained on full states while the actor (or policy) gets rendered images as input. We show experimentally on a range of simulated tasks that using these asymmetric inputs significantly improves performance. Finally, we combine this method with domain randomization and show real robot experiments for several tasks like picking, pushing, and moving a block. We achieve this simulation to real world transfer without training on any real world data.

## Authors

## Related articles

[View all](https://openai.com/news/)
