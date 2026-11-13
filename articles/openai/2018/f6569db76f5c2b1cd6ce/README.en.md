# OT-GAN: Improving Image Generation with Optimal Transport and Minibatch Energy Distance

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/ee744062ef5c2b4c9d06e68760f29761bf2017d72516227132cfaa7ebe6e9a0b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-03-15

The report introduces OT-GAN, combining primal optimal transport with energy distance in an objective built from two independent real-data batches and two generated batches, with repulsion between generated batches correcting the gradient bias from directly using minibatch transport distances; transport costs are cosine distances in an adversarially learned feature space, Sinkhorn matching is not differentiated through, and the generator is updated more frequently than the discriminator. In an eight-Gaussian mixture task, the model retains coverage of all modes after the discriminator is fixed, while on CIFAR-10 it achieves an Inception score of 8.47±0.12 with a batch size of 8,000; random-matching and fixed pixel-space cost ablations score 4.64 and 4.93, respectively, supporting the roles of optimal matching and learned costs. Reported scores are 8.97±0.09 on an ImageNet dog subset and 3.84±0.05 for text-conditioned bird generation, but stability depends strongly on large batches, all experiments except the toy task use eight GPUs for several days, and statistical-consistency arguments require appropriate conditions on the cost function.

## Practical use

The work can inform research on batch bias, mode coverage, and optimal-transport matching in generative-model losses. Ablations of random matching, fixed costs, and batch size help identify both the sources of performance gains and their computational costs.

## Evidence and limitations

Results cover the reported image-generation benchmarks and the comparisons selected at the time, with Inception score as the main quantitative metric, so they do not establish improvement across every aspect of generation quality. Properties under a fixed discriminator require a nondegenerate cost function, small-batch training may remain unstable, and using the representations for other tasks receives only preliminary exploration.

[Source](https://arxiv.org/pdf/1803.05573)
