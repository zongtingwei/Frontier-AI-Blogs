# Build with Nano Banana 2, our best image generation and editing model

Source: https://blog.google/innovation-and-ai/technology/developers-tools/build-with-nano-banana-2

# Build with Nano Banana 2, our best image generation and editing model

![Build with Nano Banana 2](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/BuildWith_Hero.width-200.format-webp.webp) 

Today, we’re introducing [Nano Banana 2](https://blog.google/innovation-and-ai/technology/ai/nano-banana-2) (Gemini 3.1 Flash Image), which brings high-fidelity image generation and faster, advanced editing to the new Flash model. It allows you to deploy sophisticated visual creation at scale with an amazing price-performance ratio.

![Gemini image benchmarks text-to-image](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Screenshot_2026-02-26_at_8.53.14.width-1200.format-webp.webp) 

Here’s a look at the new capabilities you can build with in [Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-3.1-flash-image-preview) or the [Gemini API](https://ai.google.dev/gemini-api/docs/image-generation). A paid api key is required to use the model on Google AI Studio.

## Improved world knowledge

Nano Banana 2 leverages the Gemini model’s broad world knowledge to create enhanced visuals using images via web search. This allows developers to generate more detailed depictions inspired by real-life references.

To show this visual grounding in action, we built an example app called “[Window Seat](https://aistudio.google.com/apps/bundled/window_seat)” that uses Nano Banana 2’s knowledge and web image search to create photorealistic window views inspired by world locations and live weather data.

## Advanced text rendering and localization

Building dynamic UI generators or creative tools requires text that is crisp and accurate. Nano Banana 2 delivers an upgrade from previous Flash image models with more reliable text rendering.

Whether you're building applications that produce images at scale or creative apps, text can now render with the same precision as the artwork. Nano Banana 2 also supports in-image localization, allowing you to generate or translate text across multiple languages directly within the image.

To show these capabilities, we built a demo app “[Global Ad Localizer](https://aistudio.google.com/apps/bundled/global_kit_generator)” that translates an advertisement into different languages for international markets. Not only does this highlight the model's advanced in-image localization by rendering translated text, it simultaneously understands and localizes the visuals as well.

## Greater creative control and consistency

[Nano Banana 2](https://ai.google.dev/gemini-api/docs/image-generation) delivers speed and visual fidelity, with vibrant lighting, richer textures and sharper details. You now have more control over these high-fidelity outputs with several advanced creative features:

- **Native aspect ratios:** Seamlessly generate or edit images to fit your project requirement, with native support for all existing aspect ratios we have now added 4:1, 1:4, 8:1 and 1:8. Find the full list of [aspect ratios supported](https://ai.google.dev/gemini-api/docs/image-generation#aspect_ratios_and_image_size).
- **New 512px resolution**: Optimize for efficiency. Joining our 1K, 2K and 4K offerings, this new resolution tier minimizes latency for rapid-fire iterations and heavy-duty pipelines.
- **Improved instruction following:** The model adheres much more strictly to complex, multi-layered developer prompts, helping to ensure the image your application requests is what is generated.
- **Configurable thinking levels:** You now have more control over the model's reasoning. Adjust thinking levels (Minimal (default) vs. High/Dynamic) to allow the model to reason through complex prompts before rendering, significantly improving output quality and prompt adherence.

Our “[Pet Passport](https://aistudio.google.com/apps/bundled/pet_passport)” demo takes a single photo of your pet and sends them on a global adventure to famous landmarks. It maintains your pet's appearance across different global destinations. For a truly custom output, we have included different creative controls settings.

## Built for production: what developers are saying

We are already seeing incredible innovation from partners who have integrated the model into their production workflows to scale their visual features:

!["By integrating Nano Banana 2’s advanced image generation and editing capabilities, Whering has been able to transform low-quality user photos into professional, studio-grade assets while preserving authentic textures. Its ability to return structured, predictable outputs has allowed our team to build quickly without sacrificing the complex image classification our users rely on" — Bianca Rangecroft, CEO, Whering](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/NanoBanana2_quote1v2.width-1200.format-webp.webp) 

!["HubX achieved a 74-76% reduction in latency—effectively making our face editing workflows 4x faster without compromising on Pro-level quality by integrating Nano Banana 2. The consistency in prompt adherence and high-fidelity output makes it the clear choice for real-time, high-throughput production needs." — Sertac Cinar, Senior Product Manager, HubX](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/NanoBanana2_quote2.width-1200.format-webp.webp) 

!["The models precision Text Rendering allows KLIPY to create accurate copy directly in meme-style assets, stickers, and emojis, while its Image Search helps us quickly find relevant Google image references and generate more relevant assets. Combined with the flexibility of custom aspect ratios and high-quality outputs, it enables us to turn creative concepts into production-ready assets at high speed." - Givi Beridze, Co-Founder & CEO, KLIPY](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/NanoBanana2_quote3.width-1200.format-webp.webp) 

![“Nano Banana 2 has performed notably well on high-complexity image generation tasks. It preserves fine-grained detail, adheres reliably to multi-constraint prompts (even with multiple simultaneous requirements), and renders human actions in a way that closely matches the intended behavior described in the prompt. - Madhav Jha, Co-Founder & CTO, Emergent](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/NanoBanana2_quote4v3.width-1200.format-webp.webp) 

## Build with Nano Banana 2 today

You can start building via a paid api key with Nano Banana 2 today. The model is available now via the [Gemini API](https://ai.google.dev/gemini-api/docs/image-generation) in [Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-3.1-flash-image-preview), for enterprise deployment on [Vertex AI](https://cloud.google.com/vertex-ai?e=48754805). It is available for use in [Google Antigravity](https://antigravity.google/product) and [Firebase](https://firebase.google.com/products/firebase-ai-logic). Here are a few places to get started:

- Jump right into the [Gemini API developer docs](https://ai.google.dev/gemini-api/docs/image-generation)
- Explore the app gallery and [build](https://aistudio.google.com/apps?features=chat_based_image_editing) apps in Google AI Studio with Nano Banana 2
- [Experiment](https://aistudio.google.com/prompts/new_chat?model=gemini-3.1-flash-image-preview) and test out the model in Google AI Studio
- Dive into the [cookbook](https://colab.research.google.com/github/google-gemini/cookbook/blob/main/quickstarts/Get_Started_Nano_Banana.ipynb#nano-banana-pro)

We’re excited to see what you build with Nano Banana 2.
