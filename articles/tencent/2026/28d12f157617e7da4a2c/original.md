# Introducing Hy3

Source: https://hunyuan.tencent.com/hy3

Introducing Hy3



OpenRouter

GitHub

Hugging Face

ModelScope

AtomGit


Following the Hy3 preview launch in late April, we gathered feedback from 50+ products and scaled up post-training with higher quality data. Today, we introduce Hy3, which outperforms similar-size models and rivals flagship open-source models with 2-5x parameters. It also shows significant gains in utility across various products and productivity tasks.

## Stronger Agent Capabilities
Building on Hy3 preview, we further improved the quality and diversity of post-training data while scaling up RL training. Hy3 shows solid gains across reasoning, agentic, and long-context tasks, competitive with much larger flagship models.

![Hy3 Benchmark(确认版).png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/9a5ea02f/2026070523041077_333c5c42bb6615e0dbcb4a36e66db95d.png


In productivity scenarios such as coding, office work, financial modeling, frontend design, and game development, Hy3 has made remarkable progress and can now serve as a reliable, cost-effective model option. We ran a blind evaluation with 270 experts using tasks from their work, and Hy3 scored 2.67/4, outperforming GLM-5.1 at 2.51/4. The advantage was most substantial in frontend development, data & storage, and CI/CD tasks.


# 前端

Display-oriented Frontend Design: Conceptual landing page for a nuclear fusion engine



Interactive Frontend Design: Gesture-controlled particle melting and reconstruction via webcam



# 游戏


Multi-turn Game Design: Generate a "Sunset Racing" game through multi-turn interaction in CodeBuddy.

#  办公
Task: Data Analysis - Given sales data for 101 SKUs, produce an Excel modeling analysis and a 30-page presentation.

Task: Financial Modeling - Consolidate data from three regions into a dynamically linked table of over 5,000 cells.

## More Reliable Product Experiences
Model usefulness is not fully captured by benchmarks. Based on extensive product feedback,  we identified and fixed the following issues, receiving consistently positive feedback from product teams:

- **Stability of tool calls and output formats:** We fixed multiple baseline reliability issues, bringing the model to production-grade standards across tool configurations and output constraints. Tool-call error recovery and overall efficiency improved. Hy3 also generalizes across different agent scaffoldings. On SWE-Bench Verified, accuracy variance across scaffoldings like CodeBuddy, Cline, and KiloCode remains within 4 percents.

- **Knowledge and anti-hallucination:** Guided by the ideal of "answer when grounded, state when evidence is missing, do not conflate sources or fabricate data," we implemented fine-grained data cleaning and training constraints. In internal evaluations based on real-world scenarios, Hy3's hallucination rate dropped from 12.5% to 5.4%, and commonsense error rates fell from 25.4% to 12.7%. These improvements materially reduce fact conflation, fabrication, and logical contradiction.

- **Complex context retention and multi-turn intent tracking:** Through joint optimization of SFT and RL, Hy3 improved on operational  pain points like coreference resolution, ellipsis recovery, and multi-turn constraint inheritance. On internal comprehensive multi-turn tests, the issue rate dropped from 17.4% to 7.9%. Hy3 also improved markedly on long-dialogue evals like MRCR. Its outputs are more concise while ensuring complex intents do not decay or drift over long-horizon interactions.




In our internal tests at WorkBuddy, **we saw task success rate rise from 72% with Hy3 preview to 90% with Hy3, and average completion time dropped by 34%.** The improvement was broad — data processing, document work, and research-report analysis all got  noticeably better. **Token efficiency stood out, too. We compared Hy3 with GLM-5.2 across a few common tasks:** Hy3 used 47.4% fewer tokens for document processing, and 49% fewer for presentation creation. When the model gets more tasks right and uses fewer tokens per task, it naturally becomes users’ daily driver.


The biggest change after integrating Hy3 is execution quality — users no longer have to keep fixing Excel formatting, data analysis results are ready to use, and web tools can be plugged in and run right away. We benchmarked the Hy3-powered Yuanbao Agent across five core areas: information retrieval, data processing, document workflows, everyday decision-making, and web development. **Its document-generation score improved by 7%, while web development and script-based automation improved by 6%.**


Hy3 stands out for its tool orchestration in agentic tasks. It chooses and sequences tools more effectively, avoids pointless retries, and knows when to stop. It uses fewer tokens to solve complex office tasks while still delivering reliable results. In our evaluations,  **reasoning quality for knowledge-base Q&A improved by nearly 19%, while the hallucination rate fell by 15 percentage points.** Long-form writing and proposal drafts are also better structured and need much less editing.


The hard part with multi-agent systems is getting the handoffs right. One misunderstanding early on can send everything that follows in the wrong direction. With Hy3, those handoffs are much more reliable — each step picks up where the last one left off. Across workflows such as file generation, PC diagnostics, and system operations, **we measured a 93.7% task completion rate. Instruction-following accuracy for artifact cards and action cards improved by 18.3%.** Hy3 also performed strongly on task completion time and token usage, making a real difference to both cost and efficiency.


Since Hy3 went live in Yuanbao Assistant on QQ Browser, **coding success jumped by 37.6%** across use cases such as HTML page creation and browser extension development. Web understanding and specialized research in finance and current affairs were also consistently reliable. It’s gone from "help me get started" to "build me something I can use right away".


What readers notice about a recommendation system is whether the tags fit the content and whether it recommends the right books. On our carefully curated, human-annotated benchmark for web-fiction tagging, **Hy3 improved accuracy by 14.1% over Hy3 preview and improved overall classification performance by 8.4%.** Better labels give the recommendation system a more reliable first-pass read of the content.


Users sometimes send messages like "Can you check this for me?" or "What about the one from before?" The message may be vague, but the user usually has something specific in mind. In our evaluations for AI personas and AI customer service, **Hy3 reached 98.94% intent-recognition accuracy, up from 98.28%** — identifying what users mean even when they don’t spell it out.  Hy3 navigates that ambiguity by using account and conversation context to understand what users mean — without overreaching or defaulting to a canned response.


When players ask an AI assistant for help, the last thing we want is for it to give them a wrong answer and set them back in the game. After integrating Hy3 into the AI assistant for *Path of Exile 2*, **the success rate for multi-turn reasoning and tool orchestration reached 92%, while the hallucination rate fell from 4.5% to 2.8%.** That means users no longer have to double-check every answer they get. Next, we’ll roll the assistant out to more games and bring that experience to more players.


With Hy3 in our stack, **our AI presentation generation success rate is up 15%.** We can now run the workflow end to end — from planning the outline to styling the slides — with noticeably fewer hallucinations. We’ve also seen a sharp rise in acceptance of generated front-end code. What comes out now is a working draft people can build on right away. That gives us the confidence to bring AI into more workflows across Tencent Docs.


Hy3 is open-sourced under the Apache 2.0 license on [GitHub](https://github.com/Tencent-Hunyuan/Hy3), [HuggingFace](https://huggingface.co/tencent/Hy3), [ModelScope](https://modelscope.cn/models/Tencent-Hunyuan/Hy3), and [AtomGit](https://ai.gitcode.com/tencent_hunyuan/Hy3). Through hardware-software co-optimizations, Hy3 further reduced the API price, lowering the barrier to adoption for more users and use cases.


::: center  
Hy3 API Pricing（per 1M tokens）
:::
::: center  
|Input  | Output | Cached Input |
| ------ | ------ | ------ |
|1 RMB | 4 RMB | 0.25 RMB |
:::


From rebuilding infrastructure in late January, to releasing Hy3 preview in April and Hy3 today with various product deployments, we went through an end-to-end model development loop within six months. The rebuild and evolution of Hunyuan is only beginning. We are keenly aware that many challenges remain. We will continue to solidly scale up training, improve data quality, and optimize user-experience details, while staying agile, transparent, and open.


## Appendix: Benchmark Results
![Hy3 Bench-更新版.png](https://hy-model-ap-prod-1258344703.cos.ap-guangzhou.myqcloud.com/llm-blog/default/9a5ea02f/2026070622113393_004bbe5190853d7c35825b9257672dde.png
