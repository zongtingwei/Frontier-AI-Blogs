# Introducing PaLM 2

Source: https://blog.google/innovation-and-ai/products/google-palm-2-ai-large-language-model

# Introducing PaLM 2

![a palm tree surrounded by dots and lines](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/PaLM_API_Graphics-02.width-200.format-webp.webp) 

*Updated September 12, 2023*

When you look back at the biggest breakthroughs in AI over the last decade, Google has been at the forefront of so many of them. Our groundbreaking work in foundation models has become the bedrock for the industry and the AI-powered products that billions of people use daily. As we continue to responsibly advance these technologies, there’s great potential for transformational uses in areas as far-reaching as healthcare and human creativity.

Over the past decade of developing AI, we’ve learned that so much is possible as you scale up neural networks — in fact, we’ve already seen surprising and delightful capabilities emerge from larger sized models. But we’ve learned through our research that it’s not as simple as “bigger is better,” and that research creativity is key to building great models. More recent advances in how we architect and train models have taught us how to unlock multimodality, the importance of having human feedback in the loop, and how to build models more efficiently than ever. These are powerful building blocks as we continue to advance the state of the art in AI while building models that can bring real benefit to people in their daily lives.

## Introducing PaLM 2

Building on [this work](https://ai.googleblog.com/2022/04/pathways-language-model-palm-scaling-to.html), today we’re introducing [PaLM 2](https://ai.google/static/documents/palm2techreport.pdf), our next generation language model. PaLM 2 is a state-of-the-art language model with improved multilingual, reasoning and coding capabilities.

- **Multilinguality:** PaLM 2 is more heavily trained on multilingual text, spanning more than 100 languages. This has significantly improved its ability to understand, generate and translate nuanced text — including idioms, poems and riddles — across a wide variety of languages, a hard problem to solve. PaLM 2 also passes advanced language proficiency exams at the “mastery” level.
- **Reasoning:** PaLM 2’s wide-ranging dataset includes scientific papers and web pages that contain mathematical expressions. As a result, it demonstrates improved capabilities in logic, common sense reasoning, and mathematics.
- **Coding:** PaLM 2 was pre-trained on a large quantity of publicly available source code datasets. This means that it excels at popular programming languages like Python and JavaScript, but can also generate specialized code in languages like Prolog, Fortran and Verilog.

As we continue to develop PaLM 2, we’ll also be introducing version updates for PaLM 2 as it is implemented into products.

## A versatile family of models

Even as PaLM 2 is more capable, it’s also faster and more efficient than previous models — and it comes in a variety of sizes, which makes it easy to deploy for a wide range of use cases. We’ll be making PaLM 2 available in four sizes from smallest to largest: Gecko, Otter, Bison and Unicorn. Gecko is so lightweight that it can work on mobile devices and is fast enough for great interactive applications on-device, even when offline. This versatility means PaLM 2 can be fine-tuned to support entire classes of products in more ways, to help more people.

## Powering over 25 Google products and features

At I/O today, we announced over 25 new products and features powered by PaLM 2. That means that PaLM 2 is bringing the latest in advanced AI capabilities directly into our products and to people — including consumers, developers, and enterprises of all sizes around the world. Here are some examples:

- PaLM 2’s improved multilingual capabilities are allowing us to expand [Bard](https://blog.google/technology/ai/google-bard-updates-io-2023/) to new languages, starting today. Plus, it’s powering our recently announced [coding update](https://blog.google/technology/ai/code-with-bard/).
- [**Workspace**](https://workspace.google.com/blog/product-announcements/duet-ai) features to help you write in Gmail and Google Docs, and help you organize in Google Sheets are all tapping into the capabilities of PaLM 2 at a speed that helps people get work done better, and faster.
- [**Med-PaLM 2**](https://cloud.google.com/blog/topics/healthcare-life-sciences/sharing-google-med-palm-2-medical-large-language-model), trained by our health research teams with medical knowledge, can answer questions and summarize insights from a variety of dense medical texts. It achieves state-of-the-art results in medical competency, and was the first large language model to perform at “expert” level on U.S. Medical Licensing Exam-style questions. We're now adding multimodal capabilities to synthesize information like x-rays and mammograms to one day improve patient outcomes. Med-PaLM 2 will open up to a small group of Cloud customers for feedback later this summer to identify safe, helpful use cases.

- [**Sec-PaLM** is](https://cloud.google.com/blog/products/identity-security/rsa-google-cloud-security-ai-workbench-generative-ai) a specialized version of PaLM 2 trained on security use cases, and a potential leap for cybersecurity analysis. Available through Google Cloud, it uses AI to help analyze and explain the behavior of potentially malicious scripts, and better detect which scripts are actually threats to people and organizations in unprecedented time.
- Since March, we've been previewing the PaLM API with a small group of developers. Starting today, developers can [sign up](http://g.co/palm) to use the PaLM 2 model, or customers can use the model in [**Vertex AI**](https://cloud.google.com/ai/generative-ai) with enterprise-grade privacy, security and governance. PaLM 2 is also powering [**Duet AI for Google Cloud**](https://cloud.google.com/blog/products/application-modernization/introducing-duet-ai-for-google-cloud), a generative AI collaborator designed to help users learn, build and operate faster than ever before.

## Advancing the future of AI

[PaLM 2](http://ai.google/discover/palm2) shows us the impact of highly capable models of various sizes and speeds — and that versatile AI models reap real benefits for everyone. Yet just as we’re committed to releasing the most helpful and responsible AI tools today, we’re also working to create the best foundation models yet for Google.

Our Brain and DeepMind research teams have achieved many defining moments in AI over the last decade, and we’re bringing together these two world-class teams into a single unit, to continue to accelerate our progress. [Google DeepMind](https://blog.google/technology/ai/april-ai-update/), backed by the computational resources of Google, will not only bring incredible new capabilities to the products you use every day, but responsibly pave the way for the next generation of AI models.

We’re already at work on Gemini — our next model created from the ground up to be multimodal, highly efficient at tool and API integrations, and built to enable future innovations, like memory and planning. Gemini is still in training, but it’s already exhibiting multimodal capabilities never before seen in prior models. Once fine-tuned and rigorously tested for safety, Gemini will be available at various sizes and capabilities, just like PaLM 2, to ensure it can be deployed across different products, applications, and devices for everyone’s benefit.
