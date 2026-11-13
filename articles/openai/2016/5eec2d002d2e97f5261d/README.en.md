# Infrastructure for deep learning

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-08-29

Using GANs' journey from a small prototype to ImageNet scale as an example, the article argues that research infrastructure must support fast interactive experimentation and model inspection alongside long multi-GPU jobs with experiment logging. It describes a hybrid setup combining owned servers with AWS, containerized Kubernetes scheduling, and the release of kubernetes-ec2-autoscaler for batch workloads, which scales resources based on job requests, drains and terminates nodes when capacity is excess, and falls back to alternate regions when capacity is insufficient.

## Practical use

Offers reference design trade-offs balancing exploration speed with large-scale training, plus scheduling ideas around scaling by task resource requests and protecting running jobs.

## Evidence and limitations

This reflects engineering practice at the time; tool versions and deployment choices are not current recommendations. No controlled evaluation of infrastructure benefits is provided, and the ImageNet scaling results fell short of the authors' expectations.

[Source](https://openai.com/index/infrastructure-for-deep-learning)
