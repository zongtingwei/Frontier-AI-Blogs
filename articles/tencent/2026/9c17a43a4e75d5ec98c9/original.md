# Inside Hy4: Tencent’s AI Team Answers Reddit’s Questions

Source: https://www.tencent.com/inside-hy4-tencents-ai-team-answers-reddits-questions

Why does an AI model sometimes spend too long thinking? What was the hardest part of building Hy4? And how do the people building these models use them in their own work? After releasing the open weights for Hy4 and Hy4 flash, Tencent’s Hy team joined Reddit’s r/LocalLLaMA community for a two-hour [Ask Me Anything (AMA)](https://www.reddit.com/r/LocalLLaMA/comments/1y15w4a/tencent_hy_team_shunyu_yao_here_ask_us_anything/) on November 21. The session drew more than 300 comments.

The team shared how it made design choices for Hy4, why it trained Hy4 flash to spend less time reasoning, and how it approaches releasing model weights responsibly. It also discussed plans for smaller models and recalled some of the toughest moments in building Hy4. We’ve picked a few exchanges to share below.

Thanks to everyone who asked a question, shared what they’d noticed, or told us what they’d like to see next.

**Q: Are the two models trained more on coding or for general purposes?**

General-purpose.

**Q: Do you think these models have reached their capacity, how much intelligence they can** “**soak”? Wanted to know if more intelligent future Hy models need to have more parameters or will you be able to offer stronger models with the same size, like a post-trained Hy4?**

We believe Hy4 still has significant room for improvement, especially through post-training. We are putting a lot of effort into large-scale RL, while continuing to improve user experience and model safety. Stay tuned for future updates!

We also plan to train larger models. We strongly believe in scaling and remain committed to it!

**Q: Do you think Hy4 is currently capable of RSI to its next generation if left on its own? In addition, do you have benchmarks in which you measure this ability and are capable of testing autonomy outside of n hours + m tool calls of auto implementation?**

Our RSI capabilities are still at an early stage. We have developed several internal benchmarks to evaluate key aspects of RSI.

Our current priority is to build solid foundations, improve model intelligence, and work closely with our products to deliver a better user experience.

#### Q: What was the strongest architectural alternative to the final Hy4 design that the team seriously considered but rejected, and why?

We went back and forth between GQA and MLA for quite a while. MLA has significantly higher compute intensity than GQA, which made spec decoding on inference GPUs compute-bound. However, at the same KV cache size, MLA delivers better model quality than GQA. Fortunately, with the introduction of DSA, we were able to bring down MLA’s compute intensity during decoding. That ultimately tipped the balance, and we decided to go with MLA.

**Q: With Shunyu leading the charge (huge fan of your original ReAct work): when training Hy4 and Hy4 Flash for long-horizon agent/CLI loops, what was the hardest reward-hacking or state-drift failure mode you had to solve in multi-turn RL?**

The hardest challenge was reward hacking caused by gaps in environment design. For example, preventing agents from searching online for answers instead of actually solving the tasks.

**Q: Welcome! Like Hy4 preview, the full release of Hy4 still sometimes spends too long reasoning. Does this overthinking come from the RL reward design or from the distribution of the training data? Can the model learn when to stop?**

The goal of Hy4 is to maximize intelligence, so long CoT is a known issue. However, it enables us to distill it down to Hy4 flash with good cost efficiency. For flash, we use RL to make sure CoT is short.

**Q: What was the most difficult behavior to improve during post-training?**

Overthinking.

**Q: Great to see the red-teaming details for Hy4. Usually, heavy safety tuning makes open models refuse basic pentesting, reverse engineering, or CTF tasks. How did you guys avoid over-refusal on those dual-use coding prompts?**

For cybersecurity training, we focus on defensive tasks, vulnerability analysis, and remediation, while excluding data focused on exploitation and offensive attacks. We also conduct red-team evaluations to assess potential risks.

Avoiding over-refusal remains an important area for improvement.

**Q: How much thought have you given to creative writing/readability? One of the major things that would make me switch away from Qwen 3.8 Flash Next would be having a model that is far more readable and understandable when explaining things.**

We also think creative writing/readability are very important, and we’re making them a key priority for improvement.

We still have room to improve. Sometimes one good example does more than five paragraphs.

**Q: What has been the most difficult moment for you personally during development?**

For me, it was scaling from Hy3 to Hy4. We didn’t do as many detailed ablation studies on the data as I would’ve liked, so there was a lot of uncertainty going into training. I was honestly pretty nervous at the beginning of training.

**Q: What was the biggest joy for you personally during the development itself, besides the release of your work?**

Luckily, the training went surprisingly smoothly in the end. It felt like going all-in on a bet and actually winning 🙂

**Q: What is your team’s approach to using LLMs for your own work? Do you use open-source models, your own internal ones, or closed-source?**

We use excellent models, regardless of whether they are open-source or not. Of course, Hy models are widely used internally.

**Q: How do you feel about contributing to open-weight models?**

It’s incredibly rewarding to contribute to the open-source community, especially when we see so many people paying attention to our work.

**Q: If you had a wish, what would you wish an LLM could do for you in the future?**

As a huge foodie, I’d love an LLM that could invent entirely new recipes for me, and actually make sure they taste exactly the way I like!
