# Gemma 2 is now available to researchers and developers

Source: https://blog.google/innovation-and-ai/technology/developers-tools/google-gemma-2

# Gemma 2 is now available to researchers and developers

AI has the potential to address some of humanity's most pressing problems — but only if everyone has the tools to build with it. That's why earlier this year [we introduced Gemma](https://blog.google/technology/developers/gemma-open-models/), a family of lightweight, state-of-the-art open models built from the same research and technology used to create the [Gemini models](https://deepmind.google/technologies/gemini/). We’ve continued to grow the Gemma family with [CodeGemma](https://www.kaggle.com/models/google/codegemma), [RecurrentGemma](https://www.kaggle.com/models/google/recurrentgemma) and [PaliGemma —](https://www.kaggle.com/models/google/paligemma) each offering unique capabilities for different AI tasks and easily accessible through integrations with partners like Hugging Face, NVIDIA and Ollama.

Now we’re officially releasing [Gemma 2](https://blog.google/technology/ai/google-gemini-update-flash-ai-assistant-io-2024/#next-generation:~:text=on%20Android.-,Next%20generation%20of%20open%20models,-Today%2C%20we%E2%80%99re%20also) to researchers and developers globally. Available in both 9 billion (9B) and 27 billion (27B) parameter sizes, Gemma 2 is higher-performing and more efficient at inference than the first generation, with significant safety advancements built in. In fact, at 27B, it offers competitive alternatives to models more than twice its size, delivering the kind of performance that was only possible with proprietary models as recently as December. And that’s now achievable on a single NVIDIA H100 Tensor Core GPU or TPU host, significantly reducing deployment costs.

## A new open model standard for efficiency and performance

We built Gemma 2 on a redesigned architecture, engineered for both exceptional performance and inference efficiency. Here’s what makes it stand out:

- **Outsized performance:** At 27B, Gemma 2 delivers the best performance for its size class, and even offers competitive alternatives to models more than twice its size. The 9B Gemma 2 model also delivers class-leading performance, outperforming Llama 3 8B and other open models in its size category. For detailed performance breakdowns, check out the [technical report](http://goo.gle/gemma2report).
- **Unmatched efficiency and cost savings:** The 27B Gemma 2 model is designed to run inference efficiently at full precision on a single Google Cloud TPU host, [NVIDIA A100 80GB Tensor Core GPU](https://www.nvidia.com/en-us/data-center/a100/), or [NVIDIA H100 Tensor Core GPU](https://www.nvidia.com/en-us/data-center/h100/), significantly reducing costs while maintaining high performance. This allows for more accessible and budget-friendly AI deployments.
- **Blazing fast inference across hardware:** Gemma 2 is optimized to run at incredible speed across a range of hardware, from powerful gaming laptops and high-end desktops, to cloud-based setups. Try Gemma 2 at full precision in [Google AI Studio](https://aistudio.google.com/app/prompts/new_chat?model=gemma-2-27b-it), unlock local performance with the quantized version with [Gemma.cpp](https://github.com/google/gemma.cpp) on your CPU, or try it on your home computer with an [NVIDIA RTX](https://www.nvidia.com/en-us/geforce/rtx/) or GeForce RTX via Hugging Face Transformers.

![A chart showing Gemma 2 performance benchmarks](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Gemma_2_performance_final.width-1200.format-webp.webp) 

## Built for developers and researchers

Gemma 2 is not only more powerful, it's designed to more easily integrate into your workflows:

- **Open and accessible:** Just like the original Gemma models, Gemma 2 is available under our commercially-friendly [Gemma license](https://ai.google.dev/gemma/terms), giving developers and researchers the ability to share and commercialize their innovations.
- **Broad framework compatibility:** Easily use Gemma 2 with your preferred tools and workflows thanks to its compatibility with major AI frameworks like [Hugging Face](http://huggingface.co/google/gemma-2-9b) Transformers, and JAX, PyTorch and TensorFlow via native Keras 3.0, vLLM, [Gemma.cpp](https://github.com/google/gemma.cpp), [Llama.cpp](https://github.com/ggerganov/llama.cpp) and [Ollama](https://ollama.com/library/gemma2). In addition, Gemma is optimized with [NVIDIA TensorRT-LLM](https://developer.nvidia.com/tensorrt) to run on NVIDIA-accelerated infrastructure or as an [NVIDIA NIM](https://build.nvidia.com/google/gemma-2-27b-it) inference microservice, with optimization for [NVIDIA’s NeMo](https://www.nvidia.com/en-us/ai-data-science/products/nemo/) to come. You can fine-tune today with Keras and Hugging Face. We are actively working to enable additional parameter-efficient fine-tuning options.
- **Effortless deployment:** Starting next month, Google Cloud customers will be able to easily deploy and manage Gemma 2 on [Vertex AI](https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/gemma2).

Explore the new [Gemma Cookbook](https://github.com/google-gemini/gemma-cookbook), a collection of practical examples and recipes to guide you through building your own applications and fine-tuning Gemma 2 models for specific tasks. Discover how to easily use Gemma with your tooling of choice, including for common tasks like retrieval-augmented generation.

## Responsible AI development

We're committed to providing developers and researchers with the resources they need to build and deploy AI responsibly, including through our [Responsible Generative AI Toolkit](https://ai.google.dev/responsible). The recently open-sourced [LLM Comparator](https://github.com/pair-code/llm-comparator) helps developers and researchers with in-depth evaluation of language models. Starting today, you can use the companion Python library to [run comparative evaluations](https://colab.research.google.com/github/PAIR-code/llm-comparator/blob/main/python/notebooks/basic_demo.ipynb) with your model and data, and visualize the results in the app. Additionally, we’re actively working on open sourcing our text watermarking technology, [SynthID](https://deepmind.google/technologies/synthid/), for Gemma models.

When training Gemma 2, we followed our robust internal safety processes, filtering pre-training data and performing rigorous testing and evaluation against a comprehensive set of metrics to identify and mitigate potential biases and risks. We publish our results on a large set of public benchmarks related to safety and representational harms.

![A chart showing Gemma 2 safety evaluations](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Gemma_2_safety_eval_chart_.width-1200.format-webp.webp) 

## Projects built with Gemma

Our first Gemma launch led to more than 10 million downloads and countless inspiring projects. [Navarasa](https://www.youtube.com/watch?v=ZhExnit0UdM), for instance, used Gemma to create a model rooted in India’s linguistic diversity.

Now, Gemma 2 will help developers get even more ambitious projects off the ground, unlocking new levels of performance and potential in their AI creations. We'll continue to explore new architectures and develop specialized Gemma variants to tackle a wider range of AI tasks and challenges. This includes an upcoming 2.6B parameter Gemma 2 model, designed to further bridge the gap between lightweight accessibility and powerful performance. You can learn more about this upcoming release in the [technical report](http://goo.gle/gemma2report).

## Getting started

Gemma 2 is now available in [Google AI Studio](https://aistudio.google.com/app/prompts/new_chat?model=gemma-2-27b-it), so you can test out its full performance capabilities at 27B without hardware requirements. You can also download Gemma 2’s model weights from [Kaggle](https://www.kaggle.com/models/google/gemma-2) and [Hugging Face Models](http://huggingface.co/google/gemma-2-9b), with [Vertex AI Model Garden](https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/gemma2) coming soon.

To enable access for research and development, Gemma 2 is also available free of charge through [Kaggle](https://www.kaggle.com/models/google/gemma-2) or via a free tier for Colab notebooks. First-time Google Cloud customers may be eligible for [$300 in credits](https://cloud.google.com/free/docs/free-cloud-features). Academic researchers can apply for the [Gemma 2 Academic Research Program](https://ai.google.dev/gemma#research) to receive Google Cloud credits to accelerate their research with Gemma 2. [Applications](https://docs.google.com/forms/d/1bs8Uy5SKg2iivaXKbBPEyHnSmF7Q91cyB007yK8iT8s/edit) are open now through August 9.
