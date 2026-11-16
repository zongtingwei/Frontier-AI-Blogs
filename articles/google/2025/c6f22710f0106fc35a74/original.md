# New tools in Google AI Studio to explore, debug and share logs

Source: https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-studio-logs-datasets

# New tools in Google AI Studio to explore, debug and share logs

![Google AI Studio logo on a plain black background](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/0057-AIfD-Logging-Datasets-Keywor.width-200.format-webp_o9AZcqE.webp) 

We’re introducing a new [logs and datasets](https://aistudio.google.com/logs) feature in Google AI Studio, to help developers assess the quality of AI outputs and build with more confidence.

A key challenge in developing AI-first applications is getting consistent, high-quality results — especially as you iterate and grow. These new tools help to improve observability and streamline your debugging workflows, giving you quick and simple insights into how your application is working for both you and your end users. They also lay the groundwork for a broader set of evaluation capabilities.

The new logging and datasets tool in Google AI Studio

![A screenshot of the Google AI Studio UI showing a logs table layered partially over a screenshot of the corresponding AI Studio app.](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/sales-assist-applet-logs_1.width-1200.format-webp.webp) 

**Easily track everything, no new code required**

Setup is simple: All you need to do is click “Enable logging” in the AI Studio dashboard to make API calls for your [billing-enabled project](https://ai.google.dev/gemini-api/docs/pricing) visible in the dashboard. This will automatically track all supported GenerateContent API calls from that billing-enabled Cloud project — whether they’re successful or not. This creates a user interaction history for your AI systems without requiring code changes.

You can get logging at no monetary cost in all regions where the Gemini API is available. Use the table to view response codes and filter by status to quickly identify logs to debug. You can also dive into specific log attributes, like inputs, outputs, and API tool usage, to trace a user complaint back to the exact model interaction. This makes debugging, testing, and refining your app much more effective.

Click "Enable Logging" and get interaction history for all API calls from there on

**Turn insights into product excellence**

Every user interaction is a chance to improve your product and the model’s ability to deliver better responses. You can export your logs as specific datasets (in CSV or JSONL format) for testing and offline evaluation. By identifying examples in your logs where quality and performance dipped (or excelled), you can build a reliable and reproducible baseline of expected results.

You can use these datasets for prompt refinement, performance tracking and more. For example, you can use the Gemini Batch API to run batch evaluations using datasets built up over time, see the [Datasets Cookbook](https://github.com/google-gemini/cookbook/blob/main/examples/Datasets.ipynb) for an example. This allows you to test the changes to your Gemini model selection or application logic before you deploy them to users.

You also have the option to share specific datasets with Google to provide feedback on end-to-end model behavior for your specific use case. Shared datasets will be used to improve and develop Google products and services, including improving and training our models.

Create datasets and filter by status, share feedback with Google and export as needed

**Get started today**

Start prototyping and building AI-first apps in the [Google AI Studio Build](https://aistudio.google.com/apps) mode. Once you enable logging at the project level, you can monitor your application from its first prototype all the way to production. Read more about the tools in [our docs](https://ai.google.dev/gemini-api/docs/logs-datasets) and join our [Developer Forum](https://discuss.ai.google.dev/c/gemini-api/4) to share feedback.
