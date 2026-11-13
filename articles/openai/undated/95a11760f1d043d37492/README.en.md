# GPU Kernels for Block-Sparse Weights: The OpenAI Blocksparse Technical Report

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/ecf084f288f8081c55937eb3be6f9712a14c4249157c5ad8d036a9bf8af964f9.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

Scott Gray, Alec Radford, and Diederik P. Kingma present highly optimized GPU kernels for block-sparse matrix multiplication and convolution in neural networks, packaged as TensorFlow ops and integrable with other frameworks; the kernels support arbitrary block sizes with optimizations for 8×8, 16×16, and 32×32 blocks, fully configurable block-level sparsity patterns, fp16 and fp32, and auxiliary operations including layer normalization and dropout. Benchmarks on an NVIDIA Pascal Titan X with minibatch size 32 and block size 32 show speedups over cuBLAS approaching 1/(1−s/100), where s is the sparsity percentage, while cuBLAS-based block partitioning and cuSPARSE baselines reached no more than roughly 50 GFLOPS and were generally one to two orders of magnitude slower; a Small-World LSTM using deep updates and Watts–Strogatz and Barabási–Albert connectivity achieved 1.048 bits per byte on Amazon Reviews byte-level generative modeling with approximately 97% sparsity and a state size of 18,432, versus 1.058 for a dense model with a state size of 3,168, and reduced linear sentiment-classification error on the IMDB document-level dataset from 5.91% to 5.01%. For PixelCNN++, block-diagonal grouped convolutions enabled a fourfold increase in depth at approximately unchanged parameter count, achieving 2.90 bits per dimension on CIFAR-10 generative modeling, which the report described as the best published result at the time.

## Practical use

The report helps readers assess kernel capabilities, API design, and measured performance limits for efficient GPU training or inference with block-sparse linear and convolutional layers. Its experiments combining sparsity with wider or deeper networks at approximately fixed parameter counts offer methodological references for large-state LSTMs and grouped-convolution models.

## Evidence and limitations

Performance results are reported for specific hardware, including Titan X and P100, batch sizes, and block sizes and may differ elsewhere; Small-World LSTM and sentiment-classification findings rely on particular corpora such as Amazon Reviews and author-reported comparison baselines, while block-sparse convolution was tested on a single PixelCNN++ benchmark. The kernels were released as TensorFlow ops at the time, compatibility with later frameworks and hardware was not verified in the report, and directions such as learning sparse structures remain proposed research ideas.

[Source](https://cdn.openai.com/blocksparse/blocksparsepaper.pdf)
