# Infrastructure for Deep Learning: OpenAI's Tech Stack and the Open-Sourced kubernetes-ec2-autoscaler

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-08-29

The post describes how deep learning research moves from fast, small-scale experiment iteration to large multi-GPU, multi-day jobs, and outlines OpenAI's infrastructure choices at the time: Python/TensorFlow, a hybrid of self-built Titan X servers and AWS, and Terraform/Chef/Packer configuration management, with a GAN minibatch discrimination experiment illustrating resource needs at different stages. OpenAI also open-sourced kubernetes-ec2-autoscaler, a batch-oriented Kubernetes scaling manager that directly resizes AWS Auto Scaling groups to match cluster resource demand, drains nodes before termination, supports multiple Auto Scaling groups, GPU/memory resources, and spillover across AWS regions.

## Practical use

When building your own deep learning training platform, you can reference its software stack (Python, TensorFlow, Anaconda), configuration toolchain (Terraform, Chef, Packer, VPN/NFS), and scheduling approach, or directly try the open-sourced kubernetes-ec2-autoscaler to manage Kubernetes node scaling on AWS based on batch job demand.

## Evidence and limitations

The content reflects technology choices from the post's publication (e.g., Python 2.7, Theano, Titan X), so tool versions and best practices may now be outdated. The scaler requires worker nodes to sit in AWS Auto Scaling groups, and AWS capacity at the time was still limited, so bursty loads needed backup regions.

[Source](https://openai.com/index/infrastructure-for-deep-learning)
