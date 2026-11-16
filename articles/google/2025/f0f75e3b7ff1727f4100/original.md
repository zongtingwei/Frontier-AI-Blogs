# FunctionGemma: Bringing bespoke function calling to the edge

Source: https://blog.google/innovation-and-ai/technology/developers-tools/functiongemma

# FunctionGemma: Bringing bespoke function calling to the edge

![FunctionGemma Logo text](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/FunctionGemma-Keyword_RD1-V01.width-200.format-webp.webp) 

It has been a transformative year for the Gemma family of models. In 2025, we have grown from 100 million to over 300 million downloads while demonstrating the [transformative potential of open models](https://blog.google/technology/developers/developers-changing-lives-with-gemma-3n/), from defining state-of-the-art single-accelerator performance with [Gemma 3](https://blog.google/technology/developers/gemma-3/) to advancing cancer research through [the C2S Scale initiative](https://blog.google/technology/ai/google-gemma-ai-cancer-therapy-discovery/).

Since launching the [Gemma 3 270M model,](https://developers.googleblog.com/en/introducing-gemma-3-270m/) the number one request we’ve received from developers is for native function calling capabilities. We listened, recognizing that as the industry shifts from purely conversational interfaces to active agents, models need to do more than just talk — they need to act. This is particularly compelling on-device, where agents can automate complex, multi-step workflows, from setting reminders to toggling system settings. To enable this at the edge, models must be lightweight enough to run locally and specialized enough to be reliable.

Today, we are releasing FunctionGemma, a specialized version of our [Gemma 3 270M](https://developers.googleblog.com/en/introducing-gemma-3-270m/) model tuned for function calling. It is designed as a strong base for further training into custom, fast, private, local agents that translate natural language into executable API actions.

FunctionGemma acts as a fully independent agent for private, offline tasks, or as an intelligent traffic controller for larger connected systems. In this role, it can handle common commands instantly at the edge, while routing more complex tasks to models like Gemma 3 27B.

### What makes FunctionGemma unique

- **Unified action and chat:** FunctionGemma knows how to talk to both computers and humans. It can generate structured function calls to execute tools, then switch context to summarize the results in natural language for the user.
- **Built for customization:** FunctionGemma is designed to be molded, not just prompted. In our "Mobile Actions" evaluation, fine-tuning transformed the model’s reliability, boosting accuracy from a 58% baseline to 85%. This confirms that for edge agents, a dedicated, trained specialist is an efficient path to production-grade performance.
- **Engineered for the edge:** Small enough to run on edge devices like the [NVIDIA Jetson Nano](https://www.jetson-ai-lab.com/models/functiongemma) and mobile phones, the model uses Gemma’s 256k vocabulary to efficiently tokenize JSON and multilingual inputs. This makes it a strong base for fine-tuning in specific domains, reducing sequence length to ensure minimum latency and total user privacy.
- **Broad ecosystem support:** The model is supported by popular tools across the entire workflow: fine-tune with [Hugging Face Transformers](https://huggingface.co/collections/google/functiongemma), [Unsloth](https://docs.unsloth.ai/models/function-gemma), Keras or [NVIDIA NeMo](https://github.com/NVIDIA-NeMo/Automodel/blob/main/examples/llm_finetune/gemma/functiongemma_xlam.yaml) and deploy using [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM/blob/main/README.md), vLLM, [MLX](https://huggingface.co/collections/mlx-community/functiongemma), [Llama.cpp](https://huggingface.co/ggml-org/functiongemma-270m-it-GGUF), [Ollama](https://ollama.com/library/functiongemma), [Vertex AI](https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/functiongemma) or [LM Studio](https://lmstudio.ai/models/functiongemma).

FunctionGemma accuracy on Mobile Actions dataset before and after [fine-tuning](https://github.com/google-gemini/gemma-cookbook/blob/main/FunctionGemma/%5BFunctionGemma%5DFinetune_FunctionGemma_270M_for_Mobile_Actions_with_Hugging_Face.ipynb) on a held out eval set.

![Bar Graph of FunctionGemma Accuracy on Mobile Actions before and after fine-tuning](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/FunctionGemma_Chart_RD1_V01_1.width-1200.format-webp.webp) 

## When to choose FunctionGemma

FunctionGemma is the bridge between natural language and software execution. It is the right tool if:

- **You have a defined API surface:** Your application has a defined set of actions (e.g., smart home, media, navigation).
- **You are ready to fine-tune:** You need the consistent, deterministic behavior that comes from fine-tuning on specific data, rather than the variability of zero-shot prompting.
- **You prioritize local-first deployment:** Your application requires near-instant latency and total data privacy, running efficiently within the compute and battery limits of edge devices.
- **You are building compound systems:** You need a lightweight edge model to handle local actions, allowing your system to process common commands on-device and only query larger models (like Gemma 3 27B) for more complex tasks.

## How to see it in action

Let's look at how these models transform actual user experiences. You can explore these capabilities in the [Google AI Edge Gallery app](https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery&pcampaignid=web_share) through two distinct experiences: an interactive game and a developer challenge.

### Mobile Actions fine tuning

This demo reimagines assistant interaction as a fully offline capability. Whether it’s "*Create a calendar event for lunch tomorrow,*" "*Add John to my contacts*" or "*Turn on the flashlight,*" the model parses the natural language and identifies the correct OS tool to execute the command. To unlock this agent, developers are invited to use our [fine-tuning cookbook](https://github.com/google-gemini/gemma-cookbook/blob/main/FunctionGemma/%5BFunctionGemma%5DFinetune_FunctionGemma_270M_for_Mobile_Actions_with_Hugging_Face.ipynb) to build the model and load it onto their mobile device.

### TinyGarden game demo

In this interactive mini-game, players use voice commands to manage a virtual plot of land. You might say, "Plant sunflowers in the top row and water them," and the model decomposes this into specific app functions like plantCrop or waterCrop targeting specific grid coordinates. This proves that a 270M model can handle multi-turn logic to drive custom game mechanics, on a mobile phone, without ever pinging a server.

### FunctionGemma Physics Playground

Use natural language to solve fun physics simulation puzzles in [a game that runs 100% locally in your browser](https://huggingface.co/spaces/webml-community/FunctionGemma-Physics-Playground), powered by FunctionGemma and Transformers.js!

Credit: @xenovacom on X

## How to try FunctionGemma today

We are moving from an era of chatbots to an era of action. With FunctionGemma, that power now fits in your pocket.

- **Download:** Get the model on [Hugging Face](https://huggingface.co/google/functiongemma-270m-it) or [Kaggle](https://www.kaggle.com/models/google/functiongemma).
- **Learn:** Check out the [guides](https://ai.google.dev/gemma/docs/functiongemma) on [function calling templates](https://ai.google.dev/gemma/docs/functiongemma/formatting-and-best-practices), [how to sequence the model with function responses](https://ai.google.dev/gemma/docs/functiongemma/full-function-calling-sequence-with-functiongemma) and [fine-tuning](https://ai.google.dev/gemma/docs/functiongemma/finetuning-with-functiongemma).
- **Explore:** Download the updated [Google AI Edge Gallery](https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery&pcampaignid=web_share) to try the demos.
- **Build:** Access the Mobile Actions [guide](https://ai.google.dev/gemma/docs/functiongemma/mobile-actions) with a [Colab notebook](https://github.com/google-gemini/gemma-cookbook/blob/main/FunctionGemma/%5BFunctionGemma%5DFinetune_FunctionGemma_270M_for_Mobile_Actions_with_Hugging_Face.ipynb) and [dataset](https://huggingface.co/datasets/google/mobile-actions) to train your own specialized agent.
- **Deploy:** Easily publish your own models onto mobile devices using [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) or use alongside larger models on Vertex AI or NVIDIA devices like RTX PRO and DGX Spark.

We can’t wait to see the unique, private, and ultra-fast experiences you unlock on-device.
