# AI and Compute: Analysis of AI Training Compute Growth Trends

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-05-16

The blog presents an analysis showing that the compute used in the largest AI training runs has grown exponentially with a 3.4-month doubling time since 2012, increasing more than 300,000-fold over six years—far exceeding Moore's Law's roughly 2-year doubling period. Using petaflop/s-days (compute to train a single model) as the metric, the authors distinguish eras: pre-2012 growth roughly tracked Moore's Law, while post-2012 growth significantly exceeded the macro trend. The growth was driven mainly by algorithmic means of parallelizing across more chips (e.g., large batches, architecture search) and specialized hardware like GPUs and TPUs.

## Practical use

Serves as a reference framework for understanding compute as a quantifiable factor in AI progress, including the eras divided by compute (1959–2012 vs. post-2012), measurement conventions (counting additions and multiplications each as one operation, ignoring numerical precision), and the economic and hardware conditions needed for the trend to continue.

## Evidence and limitations

The analysis covers only compute capability, not algorithmic innovation or data; pre-2012 data points are order-of-magnitude estimates due to historical architectural differences and incomplete paper records (post-2012 targets accurate within 2–3x). The authors explicitly note past trends are insufficient to predict how long growth will continue, and some breakthroughs still used little compute; an updated analysis was later issued as an official report, so conclusions reflect observations at that time.

[Source](https://openai.com/index/ai-and-compute)
