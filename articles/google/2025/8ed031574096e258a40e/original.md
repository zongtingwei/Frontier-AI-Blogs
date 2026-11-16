# Start building with Gemini 3

Source: https://blog.google/innovation-and-ai/technology/developers-tools/gemini-3-developers

# Start building with Gemini 3

![Build anything with Gemini 3](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/StartBuildingwithGemini_Header.width-200.format-webp.webp) 

Today we are introducing Gemini 3, our most intelligent model that can help bring any idea to life. Built on a foundation of state-of-the-art reasoning, Gemini 3 Pro delivers unparalleled results across every major AI benchmark compared to previous versions. It also surpasses 2.5 Pro at coding, mastering both agentic workflows and complex zero-shot tasks.

![Benchmarks table with comparison numbers for Gemini 3 Pro, Gemini 2.5 Pro, Claude Sonnet 4.5 and GPT-5.1](https://storage.googleapis.com/gweb-uniblog-publish-prod/original_images/gemini_3_table_final_HLE_Tools_on_1sXRb4o.gif) 

Gemini 3 Pro fits right into existing production agent and coding workflows, while also enabling new use cases not previously possible. It’s available in preview at $2/million input tokens and $12/million output tokens for prompts 200k tokens or less through the [Gemini API](https://ai.google.dev/gemini-api/docs) in Google AI Studio and Vertex AI for enterprises (see [pricing](https://ai.google.dev/gemini-api/docs/pricing#gemini-3-pro-preview) for rate limits and full pricing details). Additionally, it can be utilized via your favorite developer tools within the broader ecosystem and is available, with rate limits, free of charge in [Google AI Studio](https://aistudio.google.com/prompts/new_chat?utm_source=the_keyword&utm_medium=blog&utm_campaign=g3-q4-25).

## Agentic coding

Developers are spending more and more time creating software with AI at their side. Building on the momentum of Gemini 2.5 Pro and all the feedback, Gemini 3 Pro serves as a new foundation of intelligence for what’s possible with an agentic coding model.

Gemini 3 Pro scores 54.2% points on Terminal-Bench 2.0, which tests a model’s tool use ability to operate a computer via terminal.

![Terminal Bench evaluation charts for Gemini 3 and other AI models](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini_3_eval_charts_terminal_be.width-1200.format-webp.webp) 

You can feel the power of this model come to life in [Google Antigravity](http://antigravity.google/), our new agentic development platform, in addition to [Gemini CLI](https://geminicli.com/), [Android Studio](https://d.android.com/studio), and other coding products like Cursor, GitHub, JetBrains, Manus, Cline and more.

## Google Antigravity

To advance how the model and IDE work together, we’re introducing [Google Antigravity](http://antigravity.google/) to showcase what’s possible with Gemini 3. It’s an agentic development platform that enables developers to operate at a higher, task-oriented level by managing agents across workspaces, while retaining a familiar AI IDE experience at its core.

It’s a faster way to develop: you act as the architect, collaborating with intelligent agents that operate autonomously across the editor, terminal, and browser. These agents plan and execute complex software tasks, communicating their work with the user via detailed artifacts. This elevates all aspects of development, from building features, UI iteration, and fixing bugs to researching and generating reports. Visit the [Google Antigravity website](http://antigravity.google/) to download the public preview at no charge, now available for MacOS, Windows and Linux.

### Gemini API

With Gemini 3, we are releasing a client-side bash tool that empowers the model to propose shell commands as part of agentic workflows for tasks such as navigating your local filesystem, driving development processes, and automating system operations. We’re pairing this with a hosted server-side bash tool for multi language code generation and secure prototyping. Available now in the Gemini API for early access partners, with general availability coming soon.

Additionally, Gemini hosted tools [Grounding with Google Search](https://ai.google.dev/gemini-api/docs/google-search) and [URL context](https://ai.google.dev/gemini-api/docs/url-context) can now be combined with structured outputs. This is especially powerful for building agentic use cases which involve fetching and extracting data and then outputting them in a specific format for downstream agentic tasks.

## Vibe coding

Gemini 3 Pro unlocks the true potential of “vibe coding”, where natural language is the only syntax you need. By significantly improving complex instruction following and deep tool use, the model can translate a high-level idea into a fully interactive app with a single prompt. It handles the heavy lifting of multi-step planning and coding details delivering richer visuals and deeper interactivity, allowing you to focus on the creative vision.

Gemini 3 Pro tops the WebDev Arena leaderboard by scoring an impressive 1487 Elo.

![Graphic showing 1487 WebDev Arena leaderboard score](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini_3_webdev_arena_leaderboar.width-1200.format-webp.webp) 

### Google AI Studio

Whether it’s building a game with a single prompt, an interactive landing page from unstructured voice notes, or a full on app from a napkin sketch, developers can bring their idea to life with Gemini 3. With this model, we pushed single prompt generation capabilities further than ever, meaning you can go from idea to AI-powered app with a single prompt, like this [retro game](https://aistudio.google.com/app/apps/bundled/synthwave_space?utm_source=the_keyword&utm_medium=blog&utm_campaign=g3-q4-25) built in Google AI Studio.

We’ve built Google AI Studio to be your fastest path from a prompt to an AI-native app. [Build mode](https://ai.studio/build?utm_source=the_keyword&utm_medium=blog&utm_campaign=g3-q4-25) lets you add AI capabilities faster than ever, automatically wiring up the right models and APIs, while features like [annotations](https://x.com/GoogleAIStudio/status/1981375306423554490) enable fast and intuitive iteration. You can start building with [Gemini 3 in Google AI Studio](https://aistudio.google.com/prompts/new_chat?model=gemini-3-pro-preview?utm_source=the_keyword&utm_medium=blog&utm_campaign=g3-q4-25) today.

## Multimodal understanding

Gemini 3 is the best model in the world for complex multimodal understanding and sets new highs on MMMU-Pro for complex image reasoning and Video MMMU for video understanding. Combining its intelligence and a 1 million-token context window, developers can see significant improvements while building key multimodal use cases. To give you more control over latency and cost, you can now [configure multimodal vision processing](https://ai.google.dev/gemini-api/docs/gemini-3?thinking=dynamic#media_resolution) with more granularity in the Gemini API based on the visual fidelity required for your application.

### Visual reasoning

Gemini 3 Pro is best-in-class for document understanding, going beyond simple OCR (Object Character Recognition) to intelligently handle complex document understanding and reasoning.

You can see the model’s vision understanding, reasoning and coding capabilities in our demo app that [brings any idea to life](https://aistudio.google.com/app/apps/bundled/bring_any_idea_to_life?utm_source=the_keyword&utm_medium=blog&utm_campaign=g3-q4-25) in Google AI Studio.

### Spatial reasoning

The model’s improved spatial understanding also drives strong performance in embodied reasoning tasks like pointing, trajectory prediction and task progression, unlocking new use cases across autonomous vehicles, XR devices and robotics.

Its spatial reasoning also powers intelligent screen understanding of desktop, mobile and OS screens delivering significant performance improvement for computer use agents. The model also understands the intent of user actions based on mouse movements and screen annotations unlocking novel experiences like this [Visual Computer](https://aistudio.google.com/app/apps/bundled/visual_computer?utm_source=the_keyword&utm_medium=blog&utm_campaign=g3-q4-25) demo app.

### Video reasoning

Gemini 3 Pro captures rapid action with high-frame-rate understanding, ensuring developers never miss a critical moment in fast-moving scenes. Beyond speed, long-context recall allows for synthesizing narratives and pinpointing specific details across hours of continuous footage.

## Build what’s next, today

Gemini 3 Pro is now integrated into many developer products and tools to seamlessly fit into your existing workflows and unlock entirely new ways to code.

- **Build with the Gemini API:** You can integrate Gemini 3 Pro immediately into your applications via Google AI Studio and Vertex AI for Enterprise. To support the model's deeper reasoning capabilities, we’re introducing a new [thinking level](https://ai.google.dev/gemini-api/docs/gemini-3?thinking=high#thinking_level) and more granular [media resolution](https://ai.google.dev/gemini-api/docs/gemini-3?thinking=high#media_resolution) parameters in the API, along with stricter validation for [thought signatures](https://ai.google.dev/gemini-api/docs/gemini-3?thinking=high#thought_signatures). This update is critical for preserving the model’s thoughts across multi-turn conversations. Check out the [Developer Guide](https://ai.google.dev/gemini-api/docs/gemini-3) for the technical breakdown and our [Prompting Guide](http://ai.google.dev/gemini-api/docs/prompting-strategies#gemini-3) to learn how to build with Gemini 3 Pro.
- **Experience the model’s agentic capabilities:** Whether you are adding AI-native features to an Android app, automating workflows through [Gemini CLI](https://geminicli.com/) or managing a fleet of autonomous agents in [Google Antigravity](http://antigravity.google/), Gemini 3 Pro provides the reliability needed for complex, agentic architectures.
- **Vibe code with Gemini 3 Pro:** [Google AI Studio](https://aistudio.google.com/prompts/new_chat?utm_source=the_keyword&utm_medium=blog&utm_campaign=g3-q4-25) is your fastest path to bring any idea to life. Get started in [Build mode](https://aistudio.google.com/apps?utm_source=the_keyword&utm_medium=blog&utm_campaign=g3-q4-25) to generate a fully functional app with a single prompt. And if you need a little inspiration, click “I’m feeling lucky” and let Gemini 3 Pro handle the creative spark and the code implementation simultaneously.

The software landscape is shifting. As AI changes *who* builds and *how* they build, we are committed to meeting you where you are — giving you the tools to push the boundaries of what’s possible.

This is just the start of the Gemini 3 era but we can’t wait to see what you build with Gemini 3 Pro!
