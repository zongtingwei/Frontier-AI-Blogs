# Introducing Community Benchmarks on Kaggle

Source: https://blog.google/innovation-and-ai/technology/developers-tools/kaggle-community-benchmarks

# Introducing Community Benchmarks on Kaggle

![A drawing of three people working on laptops, with one person's screen showing "Kaggle Benchmark Results" with "Gemini XXXX" and a large "PASS" checkmark.1](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/hero-final.width-200.format-webp.webp) 

Today, Kaggle is launching [Community Benchmarks](https://www.kaggle.com/benchmarks?type=community), which lets the global AI community design, run and share their own custom benchmarks for evaluating AI models. This is the next step after we launched [Kaggle Benchmarks last year,](https://www.kaggle.com/benchmarks) to provide trustworthy and transparent access to evaluations from top-tier research groups like [Meta’s MultiLoKo](https://www.kaggle.com/benchmarks/metaresearch/multiloko) and [Google’s FACTS suite](https://www.kaggle.com/benchmarks/google/facts).

## Why community-driven evaluation matters

AI capabilities have evolved so rapidly that it’s become difficult to evaluate model performance. Not long ago, a single accuracy score on a static dataset was enough to determine model quality. But today, as LLMs evolve into reasoning agents that collaborate, write code and use tools, those static metrics and simple evaluations are no longer sufficient.

Kaggle Community Benchmarks provide developers with a transparent way to validate their specific use cases and bridge the gap between experimental code and production-ready applications.

These real-world use cases demand a more flexible and transparent evaluation framework. Kaggle’s Community Benchmarks provide a more dynamic, rigorous and continuously evolving approach to AI model evaluation — one shaped by the users building and deploying these systems everyday.

## How to build your own benchmarks on Kaggle

Benchmarks start with building tasks, which can range from evaluating multi-step reasoning and code generation to testing tool use or image recognition. Once you have tasks, you can add them to a benchmark to evaluate and rank selected models by how they perform across the tasks in the benchmark.

Here’s how you can get started:

1. **Create a task:** Tasks test an AI model’s performance on a specific problem. They allow you to run reproducible tests across different models to compare their accuracy and capabilities.
2. **Create a benchmark:** Once you have created one or more tasks, you can group them into a Benchmark. A benchmark allows you to run tasks across a suite of leading AI models and generate a leaderboard to track and compare their performance.

Once you build your benchmark, here’s what benefits you’ll see:

- **Broad model access:** Free access (within quota limits) to state-of-the-art models from labs like Google, Anthropic, DeepSeek and more.
- **Reproducibility:** Benchmarks capture exact outputs and model interactions so results can be audited and verified.
- **Complex interactions:** They support testing for multi-modal inputs, code execution, tool use and multi-turn conversations.
- **Rapid prototyping:** They allow you to quickly design and iterate on creative new tasks.

These powerful capabilities are powered by the new [kaggle-benchmarks SDK](https://github.com/Kaggle/kaggle-benchmarks). Here are a few resources for getting started:

- **Benchmarks Cookbook:** [A guide to advanced features and use cases.](https://github.com/Kaggle/kaggle-benchmarks/blob/ci/cookbook.md)
- **Example tasks:** [Get inspired with a variety of pre-built tasks.](https://github.com/Kaggle/kaggle-benchmarks/tree/ci/documentation/examples)
- **Getting started**: [How to create your first task & benchmark](https://www.kaggle.com/docs/benchmarks#How%20to%20create%20a%20benchmark)

## How we’re shaping the future of AI evaluation

The future of AI progress depends on how models are evaluated. With Kaggle Community Benchmarks, Kagglers are no longer just testing models, they’re helping shape the next generation of intelligence.

Ready to build? Try [Community Benchmarks](https://www.kaggle.com/benchmarks?type=community) today.
