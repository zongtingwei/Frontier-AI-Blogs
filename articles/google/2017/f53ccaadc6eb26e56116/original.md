# Build and train machine learning models on our new Google Cloud TPUs

Source: https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/google-cloud-offer-tpus-machine-learning

# Build and train machine learning models on our new Google Cloud TPUs

![Article's hero media](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/tpu-v2-hero-2.width-200.format-webp.webp) 

We’re excited to announce that our second-generation Tensor Processing Units (TPUs) are coming to [Google Cloud](https://cloud.google.com) to accelerate a wide range of machine learning workloads, including both training and inference. We call them [Cloud TPUs](https://cloud.google.com/tpu/), and they will initially be available via [Google Compute Engine](https://cloud.google.com/compute/).

We’ve witnessed extraordinary advances in machine learning (ML) over the past few years. Neural networks have [dramatically improved](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html) the quality of Google Translate, [played a key role](https://www.bloomberg.com/news/articles/2015-10-26/google-turning-its-lucrative-web-search-over-to-ai-machines) in ranking Google Search results and made it [more convenient](https://googleblog.blogspot.com/2015/05/picture-this-fresh-approach-to-photos.html) to find the photos you want with Google Photos. Machine learning allowed DeepMind’s [AlphaGo](https://deepmind.com/research/alphago/) program to defeat Lee Sedol, one of the world’s top Go players, and also made it possible for software to [generate natural-looking sketches](https://research.googleblog.com/2017/04/teaching-machines-to-draw.html).

These breakthroughs required enormous amounts of computation, both to train the underlying machine learning models and to run those models once they’re trained (this is called “inference”). We’ve designed, built and deployed a family of Tensor Processing Units, or TPUs, to allow us to support larger and larger amounts of machine learning computation, first internally and now externally.

While [our first TPU](https://cloudplatform.googleblog.com/2016/05/Google-supercharges-machine-learning-tasks-with-custom-chip.html) was designed to run machine learning models quickly and efficiently—to translate a set of sentences or choose the next move in Go—those models still had to be trained separately. Training a machine learning model is even more difficult than running it, and days or weeks of computation on the best available CPUs and GPUs are commonly required to reach state-of-the-art levels of accuracy.

Research and engineering teams at Google and elsewhere have made great progress [scaling machine learning training](https://www.tensorflow.org/performance/benchmarks) using readily-available hardware. However, this wasn’t enough to meet our machine learning needs, so we designed an entirely new machine learning system to eliminate bottlenecks and maximize overall performance. At the heart of this system is the second-generation TPU we're announcing today, which can both train and run machine learning models.

![tpu-v2-hero](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/tpu-V2-hero.width-1200.format-webp.webp) 

Each of these new TPU devices delivers up to 180 teraflops of floating-point performance. As powerful as these TPUs are on their own, though, we designed them to work even better together. Each TPU includes a custom high-speed network that allows us to build machine learning supercomputers we call “TPU pods.” A TPU pod contains 64 second-generation TPUs and provides up to 11.5 petaflops to accelerate the training of a single large machine learning model. That’s a lot of computation!

Using these TPU pods, we've already seen dramatic improvements in training times. One of our new large-scale translation models used to take a full day to train on 32 of the best commercially-available GPUs—now it trains to the same accuracy in an afternoon using just one eighth of a TPU pod.

![tpu-v2-1](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/tpu-v2-1.width-1200.format-webp.webp) 

### Introducing Cloud TPUs

We’re bringing our new TPUs to [Google Compute Engine](https://cloud.google.com/compute/) as [Cloud TPUs](https://cloud.google.com/tpu/), where you can connect them to virtual machines of all shapes and sizes and mix and match them with other types of hardware, including Skylake CPUs and NVIDIA GPUs. You can program these TPUs with [TensorFlow](https://www.tensorflow.org/), the most popular open-source machine learning framework on GitHub, and we’re introducing high-level APIs, which will make it easier to train machine learning models on CPUs, GPUs or Cloud TPUs with only minimal code changes.

With Cloud TPUs, you have the opportunity to integrate state-of-the-art ML accelerators directly into your production infrastructure and benefit from on-demand, accelerated computing power without any up-front capital expenses. Since fast ML accelerators place extraordinary demands on surrounding storage systems and networks, we’re making optimizations throughout our Cloud infrastructure to help ensure that you can train powerful ML models quickly using real production data.

Our goal is to help you build the best possible machine learning systems from top to bottom. While Cloud TPUs will benefit many ML applications, we remain committed to offering a wide range of hardware on Google Cloud so you can choose the accelerators that best fit your particular use case at any given time. For example, Shazam [recently announced](https://cloudplatform.googleblog.com/2017/05/Shazam-why-cloud-GPUs-finally-make-sense.html) that they successfully migrated major portions of their music recognition workloads to NVIDIA GPUs on Google Cloud and saved money while gaining flexibility.

### Introducing the TensorFlow Research Cloud

Much of the recent progress in machine learning has been driven by unprecedentedly open collaboration among researchers around the world across both industry and academia. However, many top researchers don’t have access to anywhere near as much compute power as they need. To help as many researchers as we can and further accelerate the pace of open machine learning research, we'll make 1,000 Cloud TPUs available at no cost to ML researchers via the [TensorFlow Research Cloud](https://www.tensorflow.org/tfrc).

### Sign up to learn more

If you’re interested in accelerating training of machine learning models, accelerating batch processing of gigantic datasets, or processing live requests in production using more powerful ML models than ever before, please
[sign up today](https://services.google.com/fb/forms/tpusignup)to learn more about our upcoming Cloud TPU Alpha program. If you’re a researcher expanding the frontier of machine learning and willing to share your findings with the world, please

[sign up](https://services.google.com/fb/forms/tpusignup)to learn more about the TensorFlow Research Cloud program. And if you’re interested in accessing whole TPU pods via Google Cloud, please

[let us know](https://services.google.com/fb/forms/tpusignup)more about your needs.

![tpu-v2-3](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/tpu-v2-3.jpg) 

![tpu-v2-4](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/tpu-v2-4.jpg) 

![tpu-v2-7](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/tpu-v2-7.jpg) 

![tpu-v2-6](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/tpu-v2-6.jpg)
