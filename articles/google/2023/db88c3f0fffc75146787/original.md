# How we’re using AI to help transform healthcare

Source: https://blog.google/innovation-and-ai/technology/health/how-were-using-ai-to-help-transform-healthcare

# How we’re using AI to help transform healthcare

![Illustration of health and AI related graphics](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/health_ai_research_hero.width-200.format-webp.webp) 

For years, our team at [Google Research](https://research.google/) has worked to find solutions to seemingly impossible challenges, like [quantum computing](https://quantumai.google/) and [flood forecasting](https://sites.research.google/floodforecasting/). And we’ve also focused on doing this in healthcare — from [helping radiologists to detect breast cancer](https://health.google/caregivers/mammography/), to [supporting diabetic retinopathy screening](https://health.google/caregivers/arda/) — a domain where we believe AI can catalyze the creation of more personalized, accessible and effective solutions.

Collaborating closely with healthcare providers, researchers and industry partners, we’ve published research, created open-source tools, and built AI systems that have the potential to positively impact health outcomes for people globally. Here’s a look at how AI is transforming healthcare, how we are bringing research to reality, and some of our learnings as we build next-generation solutions.

### Exploring how generative AI can transform healthcare

Last year, we sought out to build a large language model (LLM) capable of reaching a passing score in the U.S. Medical License Exam-style questions. We built on Google’s LLM technology PaLM to fine-tune it for medicine and created [Med-PaLM](https://sites.research.google/med-palm/), which achieved state-of-the-art performance in medical question answering tasks. Our research, however, didn’t stop there. While Med-PaLM and Med-PaLM 2 allowed us to solve a long-standing grand challenge in AI, our goal is to positively impact healthcare and do that in a bold and responsible way.

Through further research and model development, we’ve continued to evaluate generative AI’s promise in medicine, identifying how we can improve the safety, accuracy and equity of these tools. With our latest [multimodal explorations in medicine](https://blog.research.google/2023/08/multimodal-medical-ai.html), we showcased [ELIXR](https://research.google/pubs/pub52569/), a novel approach to grafting LLMs with medical imaging models to create specialized multimodal models. Additionally, we’re having clinicians evaluate Med-PaLM’s performance and sharing our results publicly. Now, we’re working with partners through Google Cloud to explore how these medically fine-tuned models can transform healthcare.

### Partnering with healthcare organizations to bring research to reality

From showing that AI can help radiologists [identify signs of breast cancer in mammograms](https://health.google/caregivers/mammography/), to using [AI to contour organs](https://blog.google/technology/health/ai-llm-medpalm-research-thecheckup/) for radiotherapy, our published research has illustrated a future in which AI can help advance the field of medicine. However, without real clinical validation and application, it remains just that — *research*.

Over the past several years, we’ve learned the importance of partnering with healthcare organizations to validate our research in clinical settings. We’re working with [Jacaranda Health](https://www.jacarandahealth.org/) in Kenya to improve our fetal ultrasound AI models, with [Osaka University](https://www.osaka-u.ac.jp/en) to improve our dermatology classifiers, and with a group of [healthcare organizations](https://blog.google/technology/health/cloud-next-generative-ai-health/) to understand where and how Med-PaLM 2 technology is most helpful. Working with best-in-class research partners help us all understand how AI can support real clinical workflows.

Taking this a step further, we know that partners are key to scaling this work and improving the health of millions globally. In genomics specifically, [we’re partnering](https://blog.google/technology/health/a-new-genome-sequencing-tool-powered-with-our-technology/) with [PacBio](https://www.pacb.com/), a developer of genome sequencing instruments, to improve genomic analysis using [DeepVariant](https://github.com/google/deepvariant) and [DeepConsensus](https://github.com/google/deepconsensus).

### Sharing our learnings in building and deploying health solutions

By building AI-powered solutions that integrate into health systems and improve health outcomes, we’re often dealing with novel, complex challenges. Healthcare organizations are burdened by different tech tools, so AI systems need to quickly add value rather than contribute to the tech burden. We’ve [learned](https://blog.google/technology/health/5-myths-about-medical-ai-debunked/) a lot in our journey toward impact. From understanding the need to build more equitable datasets, to identifying the right way to embed in clinical workflows, our goal is to learn as much as possible and help others understand how to deploy health AI solutions effectively and safely.

Beyond sharing our learnings, it’s important to make our tools publicly available to health researchers and innovators. Through open sourcing technologies like [Open Health Stack](https://developers.google.com/open-health-stack) and [CXR Foundation](https://blog.research.google/2022/07/simplified-transfer-learning-for-chest.html?m=1), we’re empowering others to build next-generation digital health solutions that can save time and improve health outcomes.

Through both foundational and applied research in health AI, we hope to help people envision a future in healthcare that is more accessible, accurate, and equitable.
