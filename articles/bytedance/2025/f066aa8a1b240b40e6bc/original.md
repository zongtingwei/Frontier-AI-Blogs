# Seed Prover 1.5: Advanced Mathematical Reasoning through a Novel Agentic Architecture

Source: https://seed.bytedance.com/en/blog/seed-prover-1-5-advanced-mathematical-reasoning-through-a-novel-agentic-architecture

# Seed Prover 1.5: Advanced Mathematical Reasoning through a Novel Agentic Architecture

Date

2025-12-24

Category

Foundation models

**we have rolled out Seed Prover 1.5, a new-generation specialized model for formal mathematical reasoning**. Through large-scale Agentic Reinforcement Learning (RL) training, its reasoning capability and efficiency have advanced significantly. Compared to its predecessor, Seed Prover 1.5 generated complete, compilable, and verifiable Lean proof code for the first five IMO 2025 problems within 16.5 hours. This corresponds to a score of 35/42, reaching the gold-medal cutoff under previous IMO scoring standards.

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4og2ymjji272t.jpeg)


Performance comparison between Seed Prover 1.5 and previous SOTA methods across various benchmarks (numbers above the bars represent the total number of problems solved).

Tech Report:

https://arxiv.org/abs/2512.17260

Lean Proof Code

https://github.com/ByteDance-Seed/Seed-Prover/blob/main/SeedProver-1.5/Putnam2025.zip


## 1. Agentic Prover: A Novel Paradigm for Formal Mathematical Reasoning

**It treats Lean as a foundational tool and can autonomously invoke various auxiliary tools throughout the proving process.**

- **Mathlib Search Tool**: Similar to programmers consulting        technical documentation, the model can actively search Lean's extensive        mathematical library, Mathlib, to find applicable theorems and        definitions, rather than relying on fallible implicit memory.

- **Python Code Execution**: When facing computational tasks,        the model can write and run Python scripts to help verify intuitions.

- **Incremental Lemma Verification**: Instead of attempting        to generate a full proof in one go, the model can now decompose complex        problems into simpler, independent lemmas. Each proven lemma is stored        and reused as a building block in subsequent reasoning steps.

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4og2ymjji2vjb.jpeg)


Example of Seed Prover 1.5 using tools to solve a FATE-H problem.

**The robust performance of Seed Prover 1.5 is driven by large-scale Agentic RL.**The model underwent extensive self-exploration and training within a purpose-built environment. Thanks to the Lean compiler's absolutely objective "correct/incorrect" feedback, high-quality reward signals were provided for reinforcement learning. Experiments show that as the number of RL training steps increased, the model's proof success rate on the training set rose from an initial 50% to nearly 90%.

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4og2ymjji3xdx.jpeg)


Seed Prover 1.5 demonstrates a clear lead over Seed Prover 1.0 in both performance and efficiency (under the pass@8\*8, computational cost is approximately 0.4 GPU days per problem).

## 2. Sketch Model: Bridging the Gap Between Natural and Formal Languages

- **Signal 1:** The Lean compiler verifies the structural correctness of the            generated proof sketch.
- **Signal 2:** The Natural Language Prover checks each lemma individually. If any            lemma is mathematically invalid, the entire sketch is            rejected.
- **Signal 3:** We introduced a Rubric scoring model based on Long Chain-of-Thought            (Long-CoT) to assess the quality of the sketch at a semantic            level—evaluating whether the lemmas align with the natural language            proof, whether the decomposition granularity is appropriate, and            whether it genuinely reduces the difficulty of the original            problem.

- Natural Language Prover: Provides high-level mathematical intuition and natural language proofs.
- Sketch Model: Converts natural language proofs into lemma-Style Lean sketches.
- Agentic Prover: Executes formal proofs for each decomposed lemma in parallel.

3\. Future Outlook: AI Advancing Toward Resolving Open Mathematical Problems

- **Literature Discovery**: Enabling models to identify the most influential and relevant            papers within the vast body of mathematical literature.

- **Literature-Based Reasoning**: Empowering models to perform mathematical reasoning grounded in            the content of existing research.

- **Scalable Formalization**: Developing scalable approaches to translate new findings derived            from existing papers into formal code.
