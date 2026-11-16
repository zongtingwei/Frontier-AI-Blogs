# It’s time for developers and enterprises to build with Gemini Pro

Source: https://blog.google/innovation-and-ai/products/gemini-api-developers-cloud

# It’s time for developers and enterprises to build with Gemini Pro

![A graphic with text that says "Build with Gemini"](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Build_with_Gemini_dk_16_9_1.width-200.format-webp.webp) 

Last week, we [announced](https://blog.google/technology/ai/google-gemini-ai) Gemini, our largest and most capable AI model and the next step in our journey to make AI more helpful for everyone. It comes in three sizes: Ultra, Pro and Nano. We've already started rolling out Gemini in our products: Gemini Nano is in [Android](https://android-developers.googleblog.com/2023/12/a-new-foundation-for-ai-on-android.html), starting with [Pixel 8 Pro](https://blog.google/products/pixel/pixel-feature-drop-december-2023/), and a specifically tuned version of Gemini Pro is in [Bard](https://blog.google/products/bard/google-bard-try-gemini-ai/).

Today, we’re making Gemini Pro available for developers and enterprises to build for your own use cases, and we’ll be further fine-tuning it in the weeks and months ahead as we listen and learn from your feedback.

## Gemini Pro is available today

The first version of Gemini Pro is now accessible via the [Gemini API](https://ai.google.dev/) and here’s more about it:

- Gemini Pro outperforms other similarly-sized models on research benchmarks.
- Today’s version comes with a 32K context window for text, and future versions will have a larger context window.
- It’s free to use right now, within limits, and it will be [competitively priced](https://ai.google.dev/pricing).
- It comes with a range of features: function calling, embeddings, semantic retrieval and custom knowledge grounding, and chat functionality.
- It supports 38 languages across [180+ countries and territories worldwide](https://ai.google.dev/available_regions).
- In today’s release, Gemini Pro accepts text as input and generates text as output. We’ve also made a dedicated Gemini Pro Vision multimodal endpoint available today that accepts text and imagery as input, with text output.
- SDKs are available for Gemini Pro to help you build apps that run anywhere. [Python](https://ai.google.dev/tutorials/python_quickstart), [Android (Kotlin)](https://ai.google.dev/tutorials/android_quickstart), [Node.js](https://ai.google.dev/tutorials/node_quickstart), [Swift](https://ai.google.dev/tutorials/swift_quickstart) and [JavaScript](https://ai.google.dev/tutorials/web_quickstart) are all supported.

Gemini Pro has SDKs that help you build apps that run anywhere.

![A screenshot of a code snippet illustrating the SDKs supporting Gemini.](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/GoogleAIStudio-code_1.width-1200.format-webp.webp) 

## Google AI Studio: The fastest way to build with Gemini

[Google AI Studio](https://ai.google.dev) is a free, web-based developer tool that enables you to quickly develop prompts and then get an API key to use in your app development. You can sign into [Google AI Studio](https://ai.google.dev) with your Google account and take advantage of the free quota, which allows 60 requests per minute — 20x more than other free offerings. When you’re ready, you can simply click on “Get code” to transfer your work to your IDE of choice, or use one of the quickstart templates available in [Android Studio](https://developer.android.com/studio/preview/gemini-template), [Colab](https://ai.google.dev/tutorials/python_quickstart) or [Project IDX](http://idx.dev). To help us improve product quality, when you use the free quota, your API and Google AI Studio input and output may be accessible to trained reviewers. This data is de-identified from your Google account and API key.

Google AI Studio is a free, web-based developer tool that enables you to quickly develop prompts and then get an API key to use in your app development.

## Build with Vertex AI on Google Cloud

When it's time for a fully-managed AI platform, [you can easily transition](http://ai.google.dev/docs/migrate_to_cloud) from Google AI Studio to [Vertex AI](https://cloud.google.com/vertex-ai/), which allows for customization of Gemini with full data control and benefits from additional Google Cloud features for enterprise security, safety, privacy and data governance and compliance.

With Vertex AI, you will have access to the same Gemini models, and will be able to:

- Tune and distill Gemini with your own company’s data, and augment it with grounding to include up-to-minute information and extensions to take real-world actions.
- Build Gemini-powered search and conversational agents in a low code / no code environment, including support for retrieval-augmented generation (RAG), blended search, embeddings, conversation playbooks and more.
- Deploy with confidence. We never train our models on inputs or outputs from Google Cloud customers. Your data and IP are always your data and IP.

To read more about our new Vertex AI capabilities, visit the [Google Cloud blog](https://cloud.google.com/blog/products/ai-machine-learning/gemini-support-on-vertex-ai). You can also try Vertex AI capabilities by [creating a Google Cloud account](https://console.cloud.google.com/freetrial?redirectPath=/vertex-ai/generative).

## Gemini Pro pricing

Right now, developers have free access to Gemini Pro and Gemini Pro Vision through [Google AI Studio](https://ai.google.dev), with up to 60 requests per minute, making it suitable for most app development needs. Vertex AI developers can try the same models, with the same rate limits, at no cost until [general availability](<https://support.google.com/a/answer/11202276?hl=en#:~:text=General%20Availability%20(GA)&text=Google%20typically%20supports%20General%20Availability,the%20particular%20product%20or%20feature.>) early next year, after which there will be a charge per 1,000 characters or per image across [Google AI Studio](https://ai.google.dev/pricing) and [Vertex AI](https://cloud.google.com/vertex-ai/docs/generative-ai/pricing).

Big impact, small price: Because of our investments in TPUs, Gemini Pro can be served more efficiently.

![A screenshot of input and output prices for Gemini Pro.](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/GeminiPro-pricing-table_1.width-1200.format-webp.webp) 

## Looking ahead

We’re excited that Gemini is now available to developers and enterprises. As we continue to fine-tune it, your feedback will help us improve. You can learn more and start building with Gemini on [ai.google.dev](http://ai.google.dev/), or use [Vertex AI](https://console.cloud.google.com/vertex-ai/generative/multimodal/create/chat)’s robust capabilities on your own data with enterprise-grade controls.

Early next year, we’ll launch Gemini Ultra, our largest and most capable model for highly complex tasks, after further fine-tuning, safety testing and gathering valuable feedback from partners. We’ll also bring Gemini to more of our developer platforms like Chrome and Firebase.

We’re excited to see what you build with Gemini.
