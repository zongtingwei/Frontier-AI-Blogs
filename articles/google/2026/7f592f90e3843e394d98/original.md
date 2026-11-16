# Making it easier to understand how content was created and edited

Source: https://blog.google/innovation-and-ai/products/identifying-ai-generated-media-online

# Making it easier to understand how content was created and edited

![A chat input box mockup featuring an uploaded thumbnail of dog-themed latte art, the text "Is this generated with AI?", and action icons for adding files, voice input, and sending.](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/FINAL_SOCIAL_HERO_laWfMt0.width-200.format-webp.webp) 

As generative media becomes more advanced and accessible, it’s helpful to know where content comes from, and whether it’s been altered. Today, we’re expanding our content transparency and verification tools in Search, Gemini, Chrome, Pixel and Cloud, and deepening our partnership with the broader industry.

## Scaling our technology

Three years ago, we introduced [SynthID](https://deepmind.google/blog/identifying-ai-generated-images-with-synthid/), our industry-leading digital watermarking technology that embeds imperceptible signals into AI-generated content. Since then, we've integrated SynthID into our generative media models and products, watermarking over 100 billion images and videos and 60,000 years of audio.

Across a growing number of our generative media tools, we use [C2PA Content Credentials](https://contentcredentials.org/), the industry standard that shows how media was created and modified, with or without AI. [Pixel 10](https://security.googleblog.com/2025/09/pixel-android-trusted-images-c2pa-content-credentials.html) was the first smartphone to provide Content Credentials for images in its native camera app, and we are expanding this technology to include video on Pixel 8, 9 and 10 phones in the coming weeks.

By using this technology at the point of capture, Pixel documents when content has been captured by a camera. In an era of generative media, we believe that identifying authentic, unedited content can be just as important as knowing when a file was made or edited using AI.

## Providing more ways to verify content

Our goal is to make it easier to learn more about the content you encounter online. That’s why we recently added SynthID verification for image, video and audio to the [Gemini app](https://blog.google/innovation-and-ai/products/ai-image-verification-gemini-app/). Already, it’s been used 50 million times globally, and we’re expanding this verification capability to Search today and Chrome over the coming weeks.

You can learn about an image's origin by using Search features like Lens, AI Mode and Circle to Search, as well as Gemini in Chrome. Just ask, "Is this made with AI?” or “Is this AI generated?”

We’re also adding verification for C2PA Content Credentials, to easily check if content is an unaltered original from a camera or if it has been modified, and by what tools. This feature is rolling out in the Gemini app starting today, and it will come to Search and Chrome in the coming months. This builds on features like the [labels on YouTube](https://blog.youtube/news-and-events/disclosing-ai-generated-content/) that identify AI-generated content and our work with trusted testers on [Backstory](https://deepmind.google/blog/exploring-the-context-of-online-images-with-backstory/) to make detection tools faster and more reliable.

## Partnering across the industry

Because digital media travels across many platforms, industry-wide partnership and adoption of robust, interoperable tools is essential. More content across the web will soon carry these imperceptible watermarks, as companies like OpenAI, Kakao and ElevenLabs are bringing SynthID technology to more of their AI-generated content. This builds on our ongoing work to make content origins clearer, like [open-sourcing our SynthID text watermarking technology](https://github.com/google-deepmind/synthid-text) and [partnering with NVIDIA](https://nvidianews.nvidia.com/news/nvidia-alphabet-and-google-collaborate-on-the-future-of-agentic-and-physical-ai) to watermark AI-generated video from their [Cosmos world foundation models](https://build.nvidia.com/search?q=Cosmos&categories=models).

To help more organizations identify AI-generated media, we’re launching a new AI Content Detection API on Google Cloud’s Gemini Enterprise Agent Platform. This gives businesses a powerful way to spot AI content made by both Google and other popular models, helping them decide how to evaluate and manage media across their own platforms — whether that’s for backend operations like sorting feeds and preventing insurance fraud, or for user-facing content like fact-checking and labeling synthetic media. We’re launching with a group of trusted partners and will continue to refine the API based on their feedback.

We also continue to advocate for global standards for provenance technology as a member of the [C2PA steering committee](https://blog.google/innovation-and-ai/products/google-gen-ai-content-transparency-c2pa/). This ensures that transparency tools built into our devices work seamlessly across the platforms you use every day. For example, Meta — a fellow C2PA Steering Committee member — will start labeling camera-captured media with Content Credentials on Instagram. This means authentic photos and videos shot natively on Pixel phones will soon be recognized and labeled as such when you share them on Instagram.

![Quote from Attestiv](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Attestiv_CzAjtGt.width-1200.format-webp.webp) 

![Shutterstock quote](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/2_Shutterstock.width-1200.format-webp.webp) 

![Snap quote](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/3_Snap.width-1200.format-webp.webp) 

![Fox Sports quote](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/5_Fox_Sports.width-1200.format-webp.webp) 

![Nectar Social quote](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/6_Nectar_Social.width-1200.format-webp.webp) 

![Canva quote](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Canva_Eo5WvCR.width-1200.format-webp.webp) 

![Avid quote](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Avid_testimonial_IO2026.width-1200.format-webp.webp) 

We’ve long invested in providing helpful context about the information you find online. Content transparency is a complex challenge, but we’ll keep developing ways to push the technology forward and set a high bar for the industry. Our goal is to empower you with the tools needed to determine the history of any content you encounter.
