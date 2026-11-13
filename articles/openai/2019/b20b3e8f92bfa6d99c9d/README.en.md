# Sparse Transformer: Generating Long Sequences with Sparse Attention

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/5b6a655a493557f38d2a40fc6ed4f88f0f111ee32197cebddceb4f4fdd10b415.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2019-04-23

The report introduces Sparse Transformer, which factorizes full attention into strided and fixed sparse connections that transmit information across positions over multiple steps, reducing attention complexity from O(n²) to O(n√n) for the two-dimensional factorization studied; pre-activation residual blocks, depth-scaled initialization, recomputation during backpropagation, and specialized sparse kernels support deeper networks and longer sequences. Treating images, text, and raw audio as discrete sequences, it reports density-modeling results of 2.80 and 3.44 bits/dim on CIFAR-10 and ImageNet 64×64, outperforming the listed prior results, and 0.99 bits/byte on Enwik8, matching a larger Transformer-XL; attention-pattern effectiveness depends on the data, with fixed attention working well in this text experiment and strided attention performing substantially worse. Audio experiments span 65,536 to 1,048,576 steps, but memory constraints force parameter counts down from 152 million to 3 million while bits/byte worsens from 1.97 to 2.99, and the authors observe declining sample quality at longer lengths, so the million-step result demonstrates scalability rather than high-quality million-step generation.

## Practical use

The work provides a combined reference for sparse attention, deep-network training, and memory optimization in long-sequence autoregressive models. Its cross-modal comparisons show why connection patterns should match data structure and why likelihood, computational cost, and generation quality should be evaluated separately.

## Evidence and limitations

Density-modeling metrics do not establish semantic generation quality, and judgments of sample coherence largely reflect the authors' observations. The main ImageNet metric comes from a single run, audio results are not directly compared with prior work because of unclear data-processing details, and extremely long sequences require substantially reduced model capacity.

[Source](https://arxiv.org/pdf/1904.10509)
