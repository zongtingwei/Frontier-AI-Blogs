---
article_id: 5eec2d002d2e97f5261d
source_content_hash: 8f108c4e07326c23eec02493a47fb8dbcee4f39bc35a5044750d51ffb2b85b58
source_summary_hash: 44e21b93aed5ccb97c119b6f62b46e70efa9b0d2fffe1fa4846fd513fc5099c9
generated_at: '2026-12-18T01:59:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the quality of a group’s infrastructure is a multiplier on progress
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:31+00:00'
  input_hash: 49e93af224bc80afb45c8349f01fa081549b14f9ead47c476f117ba6514e917e
---

# Infrastructure for Deep Learning: OpenAI's Tech Stack and the Open-Sourced kubernetes-ec2-autoscaler

The post describes how deep learning research moves from fast, small-scale experiment iteration to large multi-GPU, multi-day jobs, and outlines OpenAI's infrastructure choices at the time: Python/TensorFlow, a hybrid of self-built Titan X servers and AWS, and Terraform/Chef/Packer configuration management, with a GAN minibatch discrimination experiment illustrating resource needs at different stages. OpenAI also open-sourced kubernetes-ec2-autoscaler, a batch-oriented Kubernetes scaling manager that directly resizes AWS Auto Scaling groups to match cluster resource demand, drains nodes before termination, supports multiple Auto Scaling groups, GPU/memory resources, and spillover across AWS regions.

## Practical use

When building your own deep learning training platform, you can reference its software stack (Python, TensorFlow, Anaconda), configuration toolchain (Terraform, Chef, Packer, VPN/NFS), and scheduling approach, or directly try the open-sourced kubernetes-ec2-autoscaler to manage Kubernetes node scaling on AWS based on batch job demand.

## Evidence and limitations

The content reflects technology choices from the post's publication (e.g., Python 2.7, Theano, Titan X), so tool versions and best practices may now be outdated. The scaler requires worker nodes to sit in AWS Auto Scaling groups, and AWS capacity at the time was still limited, so bursty loads needed backup regions.

[Source](https://openai.com/index/infrastructure-for-deep-learning)
