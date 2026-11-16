# Second-Generation Google Cloud TPUs for Training and Inference

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-05-17

The blog announces that second-generation Tensor Processing Units were coming to Google Cloud for both machine-learning training and inference, initially through Google Compute Engine. Each TPU device was reported to deliver up to 180 teraflops, while a pod of 64 TPUs could provide up to 11.5 petaflops; Google also reported that a large translation model moved from a full day on 32 GPUs to an afternoon at the same accuracy using one eighth of a TPU pod. Cloud TPUs supported TensorFlow, mixed CPU/GPU use, and a planned TensorFlow Research Cloud allocation of 1,000 free Cloud TPUs for researchers.

## Practical use

The announcement can help readers examine the historical design of cloud accelerators for training, inference, batch processing, and production deployment, including TPU pods, TensorFlow interfaces, and research-compute access.

## Evidence and limitations

Performance and training-time figures are Google’s own reports without full experimental configuration, cost, model-size details, or independent replication. The availability of Cloud TPU, the Alpha program, and the research cloud was described at that time and should not be treated as current service status.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-cloud-offer-tpus-machine-learning)
