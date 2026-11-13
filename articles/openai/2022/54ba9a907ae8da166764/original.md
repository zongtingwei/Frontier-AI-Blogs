# Efficient training of language models to fill in the middle

Source: https://openai.com/index/efficient-training-of-language-models-to-fill-in-the-middle

# Efficient training of language models to fill in the middle

![Efficient Training Of Language Models To Fill In The Middle](https://images.ctfassets.net/kftzwdyauwt9/78474566-f381-41aa-7fa6e57d06a9/378a1a1a3b3f3b8127d63308a4f8d803/image-7.webp?w=3840&q=90&fm=webp)

## Abstract

We show that autoregressive language models can learn to infill text after we apply a straightforward transformation to the dataset, which simply moves a span of text from the middle of a document to its end. While this data augmentation has garnered much interest in recent years, we provide extensive evidence that training models with a large fraction of data transformed in this way does not harm the original left-to-right generative capability, as measured by perplexity and sampling evaluations across a wide range of scales. Given the usefulness, simplicity, and efficiency of training models to fill-in-the-middle (FIM), we suggest that future autoregressive language models be trained with FIM by default. To this end, we run a series of ablations on key hyperparameters, such as the data transformation frequency, the structure of the transformation, and the method of selecting the infill span. We use these ablations to prescribe strong default settings and best practices to train FIM models. We have released our best infilling model trained with best practices in our API, and release our infilling benchmarks to aid future research.

## Authors

## Related articles

[View all](https://openai.com/news/)
