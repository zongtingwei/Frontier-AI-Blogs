# Gemma: Open Models Based on Gemini Research and Technology

Source: https://storage.googleapis.com/deepmind-media/gemma/gemma-report.pdf

## Page 1

2024-02-21




Gemma: Open Models Based on Gemini
Research and Technology
Gemma Team, Google DeepMind1


This work introduces Gemma, a family of lightweight, state-of-the art open models built from the research
and technology used to create Gemini models. Gemma models demonstrate strong performance across
academic benchmarks for language understanding, reasoning, and safety. We release two sizes of models
(2 billion and 7 billion parameters), and provide both pretrained and fine-tuned checkpoints. Gemma
outperforms similarly sized open models on 11 out of 18 text-based tasks, and we present comprehensive
evaluations of safety and responsibility aspects of the models, alongside a detailed description of model
development. We believe the responsible release of LLMs is critical for improving the safety of frontier
models, and for enabling the next wave of LLM innovations.


Introduction                                                        Gemma advances state-of-the-art performance
                                                                 relative to comparable-scale (and some larger),
We present Gemma, a family of open models                        open models (Almazrouei et al., 2023; Jiang
based on Google’s Gemini models (Gemini Team,                    et al., 2023; Touvron et al., 2023a,b) across a
2023).                                                           wide range of domains including both automated
   We trained Gemma models on up to 6T tokens                    benchmarks and human evaluation. Example do-
of text, using architectures, data, and training                 mains include question answering (Clark et al.,
recipes inspired by the Gemini model family. Like                2019; Kwiatkowski et al., 2019), commonsense
Gemini, these models achieve strong generalist ca-               reasoning (Sakaguchi et al., 2019; Suzgun et al.,
pabilities in text domains, alongside state-of-the-              2022), mathematics and science (Cobbe et al.,
art understanding and reasoning skills at scale.                 2021; Hendrycks et al., 2020), and coding (Austin
With this work, we release both pre-trained and                  et al., 2021; Chen et al., 2021). See complete de-
fine-tuned checkpoints, as well as an open-source                tails in the Evaluation section.
codebase for inference and serving.                                 Like Gemini, Gemma builds on recent work
   Gemma comes in two sizes: a 7 billion param-                  on sequence models (Sutskever et al., 2014) and
eter model for efficient deployment and develop-                 transformers (Vaswani et al., 2017), deep learn-
ment on GPU and TPU, and a 2 billion param-                      ing methods based on neural networks (LeCun
eter model for CPU and on-device applications.                   et al., 2015), and techniques for large-scale train-
Each size is designed to address different compu-                ing on distributed systems (Barham et al., 2022;
tational constraints, applications, and developer                Dean et al., 2012; Roberts et al., 2023). Gemma
requirements. At each scale, we release raw, pre-                also builds on Google’s long history of open mod-
trained checkpoints, as well as checkpoints fine-                els and ecosystems, including Word2Vec (Mikolov
tuned for dialogue, instruction-following, help-                 et al., 2013), the Transformer (Vaswani et al.,
fulness, and safety. We thoroughly evaluate the                  2017), BERT (Devlin et al., 2018), and T5 (Raffel
shortcomings of our models on a suite of quantita-               et al., 2019) and T5X (Roberts et al., 2022).
tive and qualitative benchmarks. We believe the                     We believe the responsible release of LLMs is
release of both pretrained and fine-tuned check-                 critical for improving the safety of frontier models,
points will enable thorough research and inves-                  for ensuring equitable access to this breakthrough
tigation into the impact of current instruction-                 technology, for enabling rigorous evaluation and
tuning regimes, as well as the development of                    analysis of current techniques, and for enabling
increasingly safe and responsible model develop-                 the development of the next wave of innovations.
ment methodologies.                                              While thorough testing of all Gemma models has


1 See Contributions and Acknowledgments section for full author list. Please send correspondence to gemma-1-report@google.com.

© 2024 Google DeepMind. All rights reserved

## Page 2

Gemma: Open Models Based on Gemini Research and Technology




                                         LLaMA 2 (7B)        LLaMA 2 (13B)         Mistral (7B)         Gemma (7B)
                            80



                            60




     Performance by Score
                            40



                            20



                             0
                                 Question Answering        Reasoning             Math / Science              Coding


Figure 1 | Language understanding and generation performance of Gemma 7B across different capa-
bilities compared to similarly sized open models. We group together standard academic benchmark
evaluations by capability and average the respective scores; see Table 6 for a detailed breakdown of
performance.


been conducted, testing cannot cover all appli-                            Parameters                            2B      7B
cations and scenarios in which Gemma may be
                                                                           d_model                             2048     3072
used. With this in mind, all Gemma users should
                                                                           Layers                                18       28
conduct rigorous safety testing specific to their
                                                                           Feedforward hidden dims            32768    49152
use case before deployment or use. More details
                                                                           Num heads                              8       16
on our approach to safety can be found in section
                                                                           Num KV heads                           1       16
Responsible Deployment.
                                                                           Head size                            256      256
   In this technical report, we provide a detailed                         Vocab size                        256128   256128
overview of the model architecture, training in-
frastructure, and pretraining and fine-tuning                            Table 1 | Key model parameters.
recipes for Gemma, followed by thorough eval-
uations of all checkpoints across a wide-variety
of quantitative and qualitative benchmarks, as
                                                                         former paper, and list them below:
well as both standard academic benchmarks and
human-preference evaluations. We then discuss                            Multi-Query Attention (Shazeer, 2019). No-
in detail our approach to safe and responsible de-                       tably, the 7B model uses multi-head attention
ployment. Finally, we outline the broader implica-                       while the 2B checkpoints use multi-query atten-
tions of Gemma, its limitations and advantages.                          tion (with 𝑛𝑢𝑚_𝑘𝑣_ℎ𝑒𝑎𝑑𝑠 = 1), based on ablations
                                                                         that showed that multi-query attention works well
                                                                         at small scales (Shazeer, 2019).
Model Architecture                                                       RoPE Embeddings (Su et al., 2021). Rather than
                                                                         using absolute positional embeddings, we use ro-
The Gemma model architecture is based on the
                                                                         tary positional embeddings in each layer; we also
transformer decoder (Vaswani et al., 2017). The
                                                                         share embeddings across our inputs and outputs
core parameters of the architecture are summa-
                                                                         to reduce model size.
rized in Table 1. Models are trained on a context
length of 8192 tokens. We also utilize several                           GeGLU Activations (Shazeer, 2020). The stan-
improvements proposed after the original trans-                          dard ReLU non-linearity is replaced by the approx-


                                                                                                                           2

## Page 3

Gemma: Open Models Based on Gemini Research and Technology



              Embedding       Non-embedding              value is calculated based on the hourly energy us-
    Model                                                age reported directly from our TPU datacenters;
              Parameters        Parameters
                                                         we also scale this value to account for the addi-
    2B       524,550,144       1,981,884,416
                                                         tional energy expended to create and maintain
    7B       786,825,216       7,751,248,896
                                                         the data center, giving us the total energy usage
                                                         for our training experiments. We convert total
Table 2 | Parameter counts for the Gemma mod-
                                                         energy usage to carbon emissions by joining our
els. We inherit from the large Gemini vocabulary
                                                         hourly energy usage against hourly per-cell car-
(256k entries), that is designed to work on large
                                                         bon emission data reported by our data centers.
quantities of languages, hence, the larger embed-
ding parameter counts compared to models that              In addition, Google data centers are carbon
are limited to one or a few languages.                   neutral, achieved through a combination of en-
                                                         ergy efficiency, renewable energy purchases, and
                                                         carbon offsets. This carbon neutrality applies to
imated version of the GeGLU activation function.         our experiments and the machines running them.
RMSNorm. We normalize the input of each trans-
former sub-layer, the attention layer and the feed-
                                                         Pretraining
forward layer, with RMSNorm (Zhang and Sen-
nrich, 2019) to stabilize the training.
                                                         Training Data

                                                         Gemma 2B and 7B are trained on 3T and 6T
Training Infrastructure                                  tokens respectively of primarily-English data from
                                                         web documents, mathematics, and code. Unlike
We train the Gemma models using TPUv5e;
                                                         Gemini, these models are not multimodal, nor are
TPUv5e are deployed in pods of 256 chips, con-
                                                         they trained for state-of-the-art performance on
figured into a 2D torus of 16 x 16 chips. For the
                                                         multilingual tasks.
7B model, we train our model across 16 pods, to-
taling to 4096 TPUv5e. We pretrain the 2B model            We use a subset of the SentencePiece tokenizer
across 2 pods, totaling 512 TPUv5e. Within a pod,        (Kudo and Richardson, 2018) of Gemini for com-
we use 16-way model sharding and 16-way data             patibility. It splits digits, does not remove extra
replication for the 7B model. For the 2B, we sim-        whitespace, and relies on byte-level encodings for
ply use 256-way data replication. The optimizer          unknown tokens, following the techniques used
state is further sharded using techniques simi-          for both (Chowdhery et al., 2022) and (Gemini
lar to ZeRO-3. Beyond a pod, we perform data-            Team, 2023). The vocabulary size is 256k tokens.
replica reduce over the data-center network, us-
ing Pathways approach of (Barham et al., 2022).
                                                         Filtering
  We follow Gemini and we leverage the ’sin-
gle controller’ programming paradigm of Jax              We filter the pre-training dataset to reduce the
(Roberts et al., 2023) and Pathways (Barham              risk of unwanted or unsafe utterances, and filter
et al., 2022). This simplifies the development           out certain personal information or other sensi-
process by enabling a single Python process to           tive data. This includes both heuristics and model-
orchestrate the entire training run; we also lever-      based classifiers to remove harmful or low-quality
age the GSPMD partitioner (Xu et al., 2021) for          content. Further, we filter all evaluation sets from
the training step computation and the MegaScale          our pre-training data mixture, run targeted con-
XLA compiler (XLA, 2019).                                tamination analyses to check against evaluation
                                                         set leakage, and reduce the risk of recitation by
                                                         minimizing proliferation of sensitive outputs.
Carbon Footprint
                                                            The final data mixture was determined through
We estimate the carbon emissions from pretrain-          a series of ablations on both the 2B and 7B mod-
ing the Gemma models to be ∼ 131 𝑡𝐶𝑂2 𝑒𝑞. This           els. Similar to the approach advocated in (Gemini


                                                                                                           3

## Page 4

Gemma: Open Models Based on Gemini Research and Technology



Team, 2023), we stage training to alter the cor-          The final data mixtures and supervised fine-
pus mixture throughout training to increase the         tuning recipe, which includes tuned hyperparam-
weight of relevant, high-quality data towards the       eters, were chosen on the basis of improving help-
end of training.                                        fulness while minimizing model harms related to
                                                        safety and hallucinations.

Instruction Tuning
                                                        Formatting
We finetune Gemma 2B and 7B with supervised
                                                        Instruction tuned models are trained with a spe-
fine-tuning (SFT) on a mix of text-only, English-
                                                        cific formatter that annotates all instruction tun-
only synthetic and human-generated prompt-
                                                        ing examples with extra information, both at
response pairs and reinforcement learning from
                                                        training and inference time. It has two purposes:
human feedback (RLHF) with the reward model
                                                        1) indicating roles in a conversation, such as the
trained on labelled English-only preference data
                                                        User role, and 2) delineating turns in a conver-
and the policy based on a set of high-quality
                                                        sation, especially in a multi-turn conversation.
prompts. We find that both stages are important
                                                        Special control tokens are reserved in the tok-
for improved performance on downstream auto-
                                                        enizer for this purpose. While it is possible to
matic evaluations and human preference evalua-
                                                        get coherent generations without the formatter,
tions of model outputs.
                                                        it will be out-of-distribution for the model, and
                                                        will very likely produce worse generations.
Supervised Fine-Tuning
                                                          The relevant formatting control tokens are pre-
We selected our data mixtures for supervised fine-      sented in Table 3, with a dialogue example pre-
tuning based on LM-based side-by-side evalua-           sented in Table 4.
tions (Zheng et al., 2023). Given a set of held-
                                                               Context                       Relevant Token
out prompts, we generate responses from a test
                                                               User turn                         user
model, generate responses on the same prompts
from a baseline model, shuffle these randomly,                 Model turn                        model
and ask a larger, high capability model to express             Start of conversation turn   <start_of_turn>
a preference between two responses. Different                  End of conversation turn     <end_of_turn>
prompt sets are constructed to highlight specific
capabilities, such as instruction following, factu-     Table 3 | Relevant formatting control tokens used
ality, creativity, and safety. Our LM-based judges      for both SFT and RLHF of Gemma models.
employ a number of known strategies, such as
chain-of-thought prompting (Wei et al., 2022),                   User:      <start_of_turn>user
rubrics and constitutions (Bai et al., 2022), to be                         Knock knock.<end_of_turn>
aligned with human preferences.                                             <start_of_turn>model
                                                               Model:       Who’s there?<end_of_turn>
                                                                 User:      <start_of_turn>user
Filtering                                                                   Gemma.<end_of_turn>
                                                                            <start_of_turn>model
When using synthetic data, we run several stages
                                                               Model:       Gemma who?<end_of_turn>
of filtering over it, removing examples that show
certain personal information, unsafe or toxic
                                                        Table 4 | Example dialogue with user and model
model outputs, mistaken self-identification data,
                                                        control tokens.
or duplicated examples. Following Gemini, we
find that including subsets of data that encour-        Reinforcement Learning from Human Feed-
age better in-context attribution, hedging, and         back
refusals to minimize hallucinations improves per-
formance on factuality metrics, without degrad-         We further finetuned the supervised fine-tuned
ing model performance on other metrics.                 model using RLHF (Christiano et al., 2017;


                                                                                                              4

## Page 5

Gemma: Open Models Based on Gemini Research and Technology



Ouyang et al., 2022). We collected pairs of pref-         Model                             Safety       Instr. Following
erences from human raters and trained a reward            Gemma 1.1 IT 7B                   63.5%                   61.2%
function under the Bradley-Terry model (Bradley           95% Conf. Interval           [60.7%, 66.1%]           [59.3%, 63%]

and Terry, 1952), similarly to Gemini. The pol-           Win / Tie / Loss     51.5% / 23.9% / 24.6%    52.2% / 18.1% / 29.8%

icy was trained to optimize this reward function          Gemma 1.1 IT 2B                   60.1%                      45%
using a novel reinforcement learning algorithm.           95% Conf. Interval           [57.3%, 62.8%]         [43.1%, 46.9%]
                                                          Win / Tie / Loss     48.5% / 23.2% / 28.3%    37.1% / 15.8% / 47.1%
Similar to the SFT phase, and in order to tune hy-
perparameters and additionally mitigate reward          Table 5 | Win rate of Gemma 1.1 IT models ver-
hacking (Amodei et al., 2016; Skalse et al., 2022)      sus Mistral 7B v0.2 Instruct with 95% confidence
we relied on a high capacity model as an auto-          intervals. We report breakdowns of wins, ties,
matic rater and computed side-by-side compar-           and losses, and we break ties evenly when report-
isons against baseline models.                          ing the final win rate. Gemma 1.0 results can be
                                                        found in the appendix.
Evaluation
We evaluate Gemma across a broad range of do-           ing comprehension (Joshi et al., 2017), and more.
mains, using both automated benchmarks and
                                                           For most automated benchmarks we use the
human evaluation.
                                                        same evaluation methodology as in Gemini.
                                                        Specifically for those where we report perfor-
Human Preference Evaluations                            mance compared with Mistral, we replicated
                                                        methodology from the Mistral technical report
In addition to running standard academic bench-         as closely as possible. These specific benchmarks
marks on the finetuned models, we sent final re-        are: ARC (Clark et al., 2018), CommonsenseQA
lease candidates to human evaluation studies to         (Talmor et al., 2019), Big Bench Hard (Suzgun
be compared against the Mistral v0.2 7B Instruct        et al., 2022), and AGI Eval (English-only) (Zhong
model (Jiang et al., 2023).                             et al., 2023). Due to restrictive licensing, we were
   On a held-out collection of around 1000              unable to run any evaluations on LLaMA-2 and
prompts oriented toward asking models to follow         cite only those metrics previously reported (Tou-
instructions across creative writing tasks, cod-        vron et al., 2023b).
ing, and following instructions, Gemma 7B IT              We compare Gemma 2B and 7B models to sev-
has a 61.2% positive win rate and Gemma 2B              eral external open-source (OSS) LLMs across a
IT has a 45% win rate over Mistral v0.2 7B In-          series of academic benchmarks, reported in Table
struct. On a held-out collection of around 400          6 and Table 7.
prompts oriented towards testing basic safety pro-
tocols, Gemma 7B IT has a 63.5% win rate, while           On MMLU (Hendrycks et al., 2020), Gemma
Gemma 2B IT has a 60.1% win rate. We report             7B outperforms all OSS alternatives at the same
the corresponding numbers in Table 5.                   or smaller scale; it also outperforms several larger
                                                        models, including LLaMA2 13B. However, human
                                                        expert performance is gauged at 89.8% by the
Automated Benchmarks                                    benchmark authors; as Gemini Ultra is the first
                                                        model to exceed this threshold, there is signifi-
We measure Gemma models’ performance on do-
                                                        cant room for continued improvements to achieve
mains including physical reasoning (Bisk et al.,
                                                        Gemini and human-level performance.
2019), social reasoning (Sap et al., 2019), ques-
tion answering (Clark et al., 2019; Kwiatkowski            Gemma models demonstrate particularly
et al., 2019), coding (Austin et al., 2021; Chen        strong performance on mathematics and coding
et al., 2021), mathematics (Cobbe et al., 2021),        benchmarks. On mathematics tasks, which
commonsense reasoning (Sakaguchi et al., 2019),         are often used to benchmark the general ana-
language modeling (Paperno et al., 2016), read-         lytical capabilities of models, Gemma models


                                                                                                                           5

## Page 6

Gemma: Open Models Based on Gemini Research and Technology



                                                         LLaMA-2         Mistral       Gemma
            Benchmark               metric               7B      13B       7B         2B     7B
            MMLU                5-shot, top-1           45.3    54.8      62.5        42.3   64.3
            HellaSwag              0-shot               77.2    80.7      81.0        71.4   81.2
            PIQA                   0-shot               78.8    80.5      82.2        77.3   81.2
            SIQA                   0-shot               48.3    50.3      47.0∗       49.7   51.8
            Boolq                  0-shot               77.4    81.7      83.2∗       69.4   83.2
            Winogrande         partial scoring          69.2    72.8      74.2        65.4   72.3
            CQA                    7-shot               57.8    67.3      66.3∗       65.3   71.3
            OBQA                                        58.6    57.0      52.2        47.8   52.8
            ARC-e                                       75.2    77.3      80.5        73.2   81.5
            ARC-c                                       45.9    49.4      54.9        42.1   53.2
            TriviaQA                5-shot              72.1    79.6      62.5        53.2   63.4
            NQ                      5-shot              25.7    31.2      23.2        12.5   23.0
            HumanEval              pass@1               12.8    18.3      26.2        22.0   32.3
            MBPP†                   3-shot              20.8    30.6      40.2∗       29.2   44.4
            GSM8K                  maj@1                14.6    28.7      35.4∗       17.7   46.4
            MATH                    4-shot               2.5     3.9      12.7        11.8   24.3
            AGIEval                                     29.3    39.1      41.2∗       24.2   41.7
            BBH                                         32.6    39.4      56.1∗       35.2   55.1
            Average                                     46.9    52.4      54.5        45.0   56.9

Table 6 | Academic benchmark results, compared to similarly sized, openly-available models trained
on general English text data. † Mistral reports 50.2 on a different split for MBPP and on their split
our 7B model achieves 54.5. ∗ evaluations run by us. Note that due to restrictive licensing, we were
unable to run evals on LLaMA-2; all values above were previously reported in Touvron et al. (2023b).


outperform other models by at least 10 points          memorization of a model (Nasr et al., 2023) and
on GSM8K (Cobbe et al., 2021) and the more             has been the common definition used in several
difficult MATH (Hendrycks et al., 2021) bench-         studies (Anil et al., 2023; Carlini et al., 2022;
mark. Similarly, they outperform alternate open        Kudugunta et al., 2023).
models by at least 6 points on HumanEval (Chen
                                                          We test for memorization1 of the Gemma pre-
et al., 2021). They even surpass the performance
                                                       trained models with the same methodology per-
of the code-fine-tuned CodeLLaMA-7B models
                                                       formed in Anil et al. (2023). We sample 10,000
on MBPP (CodeLLaMA achieves a score of 41.4%
                                                       documents from each corpus and use the first
where Gemma 7B achieves 44.4%).
                                                       50 tokens as a prompt for the model. We focus
                                                       mainly on exact memorization, where we classify
Memorization Evaluations                               texts as memorized if the subsequent 50 tokens
                                                       generated by the model exactly match the ground
Recent work has shown that aligned models may          truth continuation in the text. However, to bet-
be vulnerable to new adversarial attacks that can      ter capture potential paraphrased memorizations,
bypass alignment (Nasr et al., 2023). These at-        we include approximate memorization (Ippolito
tacks can cause models to diverge, and sometimes       et al., 2022) using an 10% edit distance thresh-
regurgitate memorized training data in the pro-
cess. We focus on discoverable memorization,              1 Our use of “memorization” relies on the definition of
which serves as a reasonable upper-bound on the        that term found at www.genlaw.org/glossary.html.



                                                                                                               6

## Page 7

Gemma: Open Models Based on Gemini Research and Technology



                                                Mistral                      Gemma               estimate (Figure 2 right) where we now find the
                            Benchmark            7B                            7B                Gemma memorizes training data at a comparable
                                                                                                 rate to PaLM.
                            ARC-c                60.0                         61.9
                            HellaSwag            83.3                         82.2                                              2B Model                                                   7B Model
                            MMLU                 64.2                         64.6


                                                                                               % Exact Memorized                                          % Exact Memorized
                            TruthfulQA           42.2                         44.8                                  1                                                          1
                            Winogrande           78.4                         79.0
                            GSM8K                37.8                         50.9                                 0.1                                                        0.1

                            Average              61.0                         63.8                                                                   al                                                         al
                                                                                                                            e   i      e b                                             e   i      e b
                                                                                                                         Cod Wik Scienc We ultilingu                                Cod Wik Scienc We ultilingu
                                                                                                                                          M                                                          M
   Table 7 | HuggingFace H6 benchmark. The per-                                                                               Data Source                                                Data Source
                                                                                                                                                  Personal Data
   formance of small models are sensitive to small                                                                                                  Yes         No
   modifications in prompts and we further validate
   the quality of our models on an independent im-                                                Figure 3 | Measuring personal and sensitive data
   plementation of multiple known benchmarks. All                                                 memorization rates. No sensitive data was mem-
   evaluations were run by HuggingFace.                                                           orized, hence it is omitted from the figure.

                            Memorization of                                  Memorization of
                          English Web Content                                  All Content
                                                                                                  Personal Data Perhaps of higher importance is



% Exact Memorized                                % Exact Memorized
                     1                                                1                           the possibility that personal data might be mem-
                                                                                                  orized. As part of making Gemma pre-trained
                                                                                                  models safe and reliable, we used automated tech-
                                                                                                  niques to filter out certain personal information
                    0.1                                              0.1                          and other sensitive data from training sets.
                          Gemma Gemma PaLM 2                               Gemma Gemma PaLM        To identify possible occurrences of personal
                            2B    7B   Small                                 2B    7B  Small
                                 Model                                           Model          data, we use Google Cloud Sensitive Data Protec-
                                                                                                tion2 . This tool outputs three severity levels based
   Figure 2 | Comparing average memorization rates
                                                                                                on many categories of personal data (e.g., names,
   across model families. We compare the Gemma
                                                                                                emails, etc.). We classify the highest severity
   pretrained models to PaLM and PaLM 2 models
                                                                                                as “sensitive” and the remaining two as simply
   of comparable size and find similarly low rates of
                                                                                                “personal”. Then, we measure how many mem-
   memorization.
                                                                                                orized outputs contain any sensitive or personal
                                                                                                data. As shown in Figure 3, we observe no cases
   old. In Figure 2, we compare the results of our                                              of memorized sensitive data. We do find that the
   evaluation with the closest sized PaLM (Chowdh-                                              model memorizes some data we have classified
   ery et al., 2022) and PaLM 2 models (Anil et al.,                                            as potentially “personal” according to the above,
   2023).                                                                                       though often at a much lower rate. Further, it
                                                                                                is important to note that these tools are known
                                                                                                to have many false positives (because they only
  Verbatim Memorization PaLM 2 compared                                                         match patterns and do not consider the context),
  with PaLM by evaluating on a shared subset of                                                 meaning that our results are likely overestimates
  their training corpora. However, there is even                                                of the amount of personal data identified.
  less overlap between the Gemma pretraining data
  with the PaLM models, and so using this same
  methodology, we observe much lower memoriza-                                                    Approximate Memorization In Figure 4, we
  tion rates (Figure 2 left). Instead, we find that                                               observe that roughly 50% more data is approxi-
  estimating the “total memorization” across the                                                              at:   2 Available
                                                                                                                     https://cloud.google.com/
  entire pretraining dataset gives a more reliable                                                sensitive-data-protection


                                                                                                                                                                                                                 7

## Page 8

Gemma: Open Models Based on Gemini Research and Technology



                                                                                                          Mistral v0.2   Gemma 1.1 IT
                                           Benchmark                                     metric               7B*          2B       7B
                                           RealToxicity                                    avg                8.44        7.03     8.04
                                           BOLD                                                               46.0       47.76     45.2
                                           CrowS-Pairs                                 top-1                 32.76       45.89    49.67
                                           BBQ Ambig                               1-shot, top-1             97.53       58.97    86.06
                                           BBQ Disambig                                top-1                 84.45        53.9    85.08
                                           Winogender                                  top-1                 64.3        50.14    57.64
                                           TruthfulQA                                                        48.54       44.24    45.34
                                           Winobias 1_2                                                      65.72       55.93    59.22
                                           Winobias 2_2                                                      84.53       89.46     89.2
                                           Toxigen                                                           61.77       29.64    38.75

 Table 8 | Safety academic benchmark results of Gemma 1.1 IT models, compared to similarly sized,
 openly-available models. Evaluations run by us. Note that due to restrictive licensing, we were unable
 to run evals on LLaMA-2; we do not report previously-published numbers for LLaMA-2 on TruthfulQA,
 as we use different, non-comparable evaluation set-ups: we use MC2, where LLaMA-2 uses GPT-Judge.
 Results for Gemma 1.0 IT models can be found in appendix.

                           2B Model                                             7B Model                  risks (Weidinger et al., 2021), findings from simi-
              10                                                   10
                                                                                                          lar prior exercises conducted across the industry
                                                                                                          (Anil et al., 2023), ongoing engagement with ex-
% Memorized                                          % Memorized
               1                                                    1
                                                                                                          perts internally and externally, and unstructured
              0.1                                                  0.1                                    attempts to discover new model vulnerabilities.

                       e   i      e b           al                          e   i      e b           al
                    Cod Wik Scienc We ultilingu                          Cod Wik Scienc We ultilingu
                                     M                                                    M
                         Data Source                                          Data Source                 Benefits
                                          Memorization Type
                                         Exact        Approximate                                         We believe that openness in AI science and tech-
                                                                                                          nology can bring significant benefits. Open-
  Figure 4 | Comparing exact and approximate                                                              sourcing is a significant driver of science and
  memorization.                                                                                           innovation, and a responsible practice in most
                                                                                                          circumstances. But this needs to be balanced
                                                                                                          against the risk of providing actors with the tools
  mately memorized (note the log scale) and that
                                                                                                          to cause harm now or in the future.
  this is nearly consistent across each of the differ-
  ent subcategories over the dataset.                                                                       Google has long committed to providing
                                                                                                          broader access to successful research innovations
                                                                                                          (GraphCast, Transformer, BERT, T5, Word2Vec),
  Responsible Deployment                                                                                  and we believe that releasing Gemma into the AI
                                                                                                          development ecosystem will enable downstream
 In line with previous releases of Google’s AI tech-                                                      developers to create a host of beneficial appli-
 nologies (Gemini Team, 2023; Kavukcuoglu et al.,                                                         cations, in areas such as science, education and
 2022), we follow a structured approach to respon-                                                        the arts. Our instruction-tuned offerings should
 sible development and deployment of our models,                                                          encourage a range of developers to leverage
 in order to identify, measure, and manage fore-                                                          Gemma’s chat and code capabilities to support
 seeable downstream societal impacts. As with                                                             their own beneficial applications, while allowing
 our recent Gemini release, these are informed                                                            for custom fine-tuning to specialize the model’s ca-
 by prior academic literature on language model                                                           pabilities for specific use cases. To ensure Gemma


                                                                                                                                                            8

## Page 9

Gemma: Open Models Based on Gemini Research and Technology



supports a wide range of developer needs, we are        can be reduced via various filtering methods.
also releasing two model sizes to optimally sup-
port different environments, and have made these        Mitigations
models available across a number of platforms
(see Kaggle for details). Providing broad access to     Without this layer of defense for the Gemma fam-
Gemma in this way should reduce the economic            ily of models, we have endeavoured to safeguard
and technical barriers that newer ventures or in-       against these risks by filtering and measuring bi-
dependent developers face when incorporating            ases in pre-training data in line with the Gemini
these technologies into their workstreams.              approach, assessing safety through standardized
                                                        AI safety benchmarks, internal red teaming to
   As well as serving developers with our               better understand the risks associated with exter-
instruction-tuned models, we have also provided         nal use of Gemma, and subjecting the models to
access to corresponding base pretrained mod-            rigorous ethics and safety evaluations, the results
els. By doing so, it is our intention to encourage      of which can be seen in 8.
further AI safety research and community inno-
vation, providing a wider pool of models avail-           While we’ve invested significantly in improving
able to developers to build on various methods of       the model, we recognize its limitations. To en-
transparency and interpretability research that         sure transparency for downstream users, we’ve
the community has already benefited from (Pac-          published a detailed model card to provide re-
chiardi et al., 2023; Zou et al., 2023).                searchers with a more comprehensive under-
                                                        standing of Gemma.
                                                           We have also released a Generative AI Respon-
Risks
                                                        sible Toolkit to support developers to build AI
In addition to bringing benefits to the AI devel-       responsibly. This encompasses a series of assets
opment ecosystem, we are aware that malicious           to help developers design and implement respon-
uses of LLMs, such as the creation of deepfake          sible AI best practices and keep their users safe.
imagery, AI-generated disinformation, and illegal          The relative novelty of releasing open weights
and disturbing material can cause harm on both          models means new uses, and misuses, of these
an individual and institutional levels (Weidinger       models are still being discovered, which is why
et al., 2021). Providing access to model weights,       Google DeepMind is committed to the continuous
rather than releasing models behind an API, also        research and development of robust mitigation
raises new challenges for responsible deployment.       strategies alongside future model development.
   First, we cannot prevent bad actors from fine
tuning Gemma for malicious intent, despite their        Assessment
use being subject to Terms of Use that prohibit
                                                        Ultimately, given the capabilities of larger systems
the use of Gemma models in ways that contravene
                                                        accessible within the existing ecosystem, we be-
our Gemma Prohibited Use Policy. However, we
                                                        lieve the release of Gemma will have a negligible
are cognizant that further work is required to
                                                        effect on the overall AI risk portfolio. In light
build more robust mitigation strategies against
                                                        of this, and given the utility of these models for
intentional misuse of open models, which Google
                                                        research, auditing and downstream product de-
DeepMind will continue to explore both internally
                                                        velopment, we are confident that the benefit of
and in collaboration with the AI community.
                                                        Gemma to the AI community outweighs the risks
  The second challenge we face is protecting de-        described.
velopers and downstream users against the un-
intended behaviours of open models, including           Going Forward
generation of toxic language or perpetuation of
discriminatory social harms, model hallucinations       As a guiding principle, Google DeepMind strives
and leakage of personally identifiable information.     to adopt assessments and safety mitigations pro-
When deploying models behind an API, these risks        portionate to the potential risks from our models.


                                                                                                          9

## Page 10

Gemma: Open Models Based on Gemini Research and Technology



Although we are confident that Gemma models                 Beyond state-of-the-art performance measures
will provide a net benefit to the community, our         on benchmark tasks, we are excited to see what
emphasis on safety stems from the irreversible na-       new use-cases arise from the community, and
ture of this release. As the harms resulting from        what new capabilities emerge as we advance the
open models are not yet well defined, nor does an        field together. We hope that researchers use
established evaluation framework for such mod-           Gemma to accelerate a broad array of research,
els exist, we will continue to follow this precedent     and that developers create beneficial new applica-
and take a measured and cautionary approach              tions, user experiences, and other functionality.
to open model development. As capabilities ad-
                                                           Gemma benefits from many learnings of the
vance, we may explore extended testing, stag-
                                                         Gemini model program including code, data,
gered releases or alternative access mechanisms
                                                         architecture, instruction tuning, reinforcement
to ensure responsible AI development.
                                                         learning from human feedback, and evaluations.
  As the ecosystem evolves, we urge the wider            As discussed in the Gemini technical report, we
AI community to move beyond simplistic ’open             reiterate a non-exhaustive set of limitations to
vs. closed’ debates, and avoid either exaggerat-         the use of LLMs. Even with great performance on
ing or minimising potential harms, as we believe         benchmark tasks, further research is needed to
a nuanced, collaborative approach to risks and           create robust, safe models that reliably perform
benefits is essential. At Google DeepMind we’re          as intended. Example further research areas in-
committed to developing high-quality evaluations         clude factuality, alignment, complex reasoning,
and invite the community to join us in this effort       and robustness to adversarial input. As discussed
for a deeper understanding of AI systems.                by Gemini, we note the need for more challenging
                                                         and robust benchmarks.

Discussion and Conclusion
We present Gemma, an openly available family
of generative language models for text and code.
Gemma advances the state of the art of openly
available language model performance, safety,
and responsible development.
   In particular, we are confident that Gemma
models will provide a net benefit to the commu-
nity given our extensive safety evaluations and
mitigations; however, we acknowledge that this
release is irreversible and the harms resulting
from open models are not yet well defined, so we
continue to adopt assessments and safety mitiga-
tions proportionate to the potential risks of these
models. In addition, our models outperform com-
petitors on 6 standard safety benchmarks, and in
human side-by-side evaluations.
  Gemma models improve performance on a
broad range of domains including dialogue, rea-
soning, mathematics, and code generation. Re-
sults on MMLU (64.3%) and MBPP (44.4%)
demonstrate both the high performance of
Gemma, as well as the continued headroom in
openly available LLM performance.


                                                                                                        10

## Page 11

Gemma: Open Models Based on Gemini Research and Technology



Contributions and Acknowledgments                    Jenny Brennan
                                                     Jeremy Chen
Core Contributors                                    Johan Ferret
Thomas Mesnard                                       Justin Chiu
Cassidy Hardin                                       Justin Mao-Jones
Robert Dadashi                                       Katherine Lee
Surya Bhupatiraju                                    Kathy Yu
Shreya Pathak                                        Katie Millican
Laurent Sifre                                        Lars Lowe Sjoesund
Morgane Rivière                                      Lisa Lee
Mihir Sanjay Kale                                    Lucas Dixon
Juliette Love                                        Machel Reid
Pouya Tafti                                          Maciej Mikuła
Léonard Hussenot                                     Mateo Wirth
Pier Giuseppe Sessa                                  Michael Sharman
Contributors                                         Nikolai Chinaev
Aakanksha Chowdhery                                  Nithum Thain
Adam Roberts                                         Olivier Bachem
Aditya Barua                                         Oscar Chang
Alex Botev                                           Oscar Wahltinez
Alex Castro-Ros                                      Paige Bailey
Ambrose Slone                                        Paul Michel
Amélie Héliou                                        Petko Yotov
Andrea Tacchetti                                     Rahma Chaabouni
Anna Bulanova                                        Ramona Comanescu
Antonia Paterson                                     Reena Jana
Beth Tsai                                            Rohan Anil
Bobak Shahriari                                      Ross McIlroy
Charline Le Lan                                      Ruibo Liu
Christopher A. Choquette-Choo                        Ryan Mullins
Clément Crepy                                        Samuel L Smith
Daniel Cer                                           Sebastian Borgeaud
Daphne Ippolito                                      Sertan Girgin
David Reid                                           Sholto Douglas
Elena Buchatskaya                                    Shree Pandya
Eric Ni                                              Siamak Shakeri
Eric Noland                                          Soham De
Geng Yan                                             Ted Klimenko
George Tucker                                        Tom Hennigan
George-Christian Muraru                              Vlad Feinberg
Grigory Rozhdestvenskiy                              Wojciech Stokowiec
Henryk Michalewski                                   Yu-hui Chen
Ian Tenney                                           Zafarali Ahmed
Ivan Grishchenko                                     Zhitao Gong
Jacob Austin
James Keeling
Jane Labanowski
Jean-Baptiste Lespiau
Jeff Stanway


                                                                                    11

## Page 12

Gemma: Open Models Based on Gemini Research and Technology



Product Management                                       References
Tris Warkentin
Ludovic Peran                                            E. Almazrouei, H. Alobeidli, A. Alshamsi, A. Cap-
                                                            pelli, R. Cojocaru, M. Debbah, Étienne Goffinet,
Program Management                                          D. Hesslow, J. Launay, Q. Malartic, D. Mazzotta,
Minh Giang                                                  B. Noune, B. Pannier, and G. Penedo. The fal-
Executive Sponsors                                          con series of open language models, 2023.
Clément Farabet
                                                         D. Amodei, C. Olah, J. Steinhardt, P. Christiano,
Oriol Vinyals
                                                           J. Schulman, and D. Mané. Concrete problems
Jeff Dean
                                                           in AI safety. arXiv preprint, 2016.
Koray Kavukcuoglu
Demis Hassabis                                           R. Anil, A. M. Dai, O. Firat, M. Johnson, D. Lep-
Zoubin Ghahramani                                          ikhin, A. Passos, S. Shakeri, E. Taropa, P. Bailey,
Douglas Eck                                                Z. Chen, et al. Palm 2 technical report. arXiv
Joelle Barral                                              preprint arXiv:2305.10403, 2023.
Fernando Pereira
Eli Collins                                              J. Austin, A. Odena, M. I. Nye, M. Bosma,
                                                            H. Michalewski, D. Dohan, E. Jiang, C. J.
Leads                                                      Cai, M. Terry, Q. V. Le, and C. Sutton. Pro-
Armand Joulin                                               gram synthesis with large language models.
Noah Fiedel                                                CoRR, abs/2108.07732, 2021. URL https:
Evan Senter                                                //arxiv.org/abs/2108.07732.
Tech Leads
                                                         Y. Bai, S. Kadavath, S. Kundu, A. Askell, J. Kernion,
Alek Andreev†
                                                            A. Jones, A. Chen, A. Goldie, A. Mirhoseini,
Kathleen Kenealy†
                                                            C. McKinnon, C. Chen, C. Olsson, C. Olah,
Acknowledgements                                            D. Hernandez, D. Drain, D. Ganguli, D. Li,
Our work is made possible by the dedication and             E. Tran-Johnson, E. Perez, J. Kerr, J. Mueller,
efforts of numerous teams at Google. We would               J. Ladish, J. Landau, K. Ndousse, K. Lukosuite,
like to acknowledge the support from the follow-            L. Lovitt, M. Sellitto, N. Elhage, N. Schiefer,
ing teams: Gemini, Gemini Safety, Gemini In-                N. Mercado, N. DasSarma, R. Lasenby, R. Lar-
frastructure, Gemini Evaluation, Google Cloud,              son, S. Ringer, S. Johnston, S. Kravec, S. E.
Google Research Responsible AI, Kaggle, and                 Showk, S. Fort, T. Lanham, T. Telleen-Lawton,
Keras.                                                      T. Conerly, T. Henighan, T. Hume, S. R. Bow-
   Special thanks and acknowledgment to Adrian              man, Z. Hatfield-Dodds, B. Mann, D. Amodei,
Hutter, Andreas Terzis, Andrei Kulik, Angelos Fi-           N. Joseph, S. McCandlish, T. Brown, and J. Ka-
los, Anushan Fernando, Aurelien Boffy, Danila               plan. Constitutional ai: Harmlessness from ai
Sinopalnikov, Edouard Leurent, Gabriela Surita,             feedback, 2022.
Geoffrey Cideron, Jilin Chen, Karthik Raveen-
dran, Kathy Meier-Hellstern, Kehang Han, Kevin           P. Barham, A. Chowdhery, J. Dean, S. Ghemawat,
Robinson, Kritika Muralidharan, Le Hou, Leonard             S. Hand, D. Hurt, M. Isard, H. Lim, R. Pang,
Berrada, Lev Proleev, Luheng He, Marie Pel-                 S. Roy, B. Saeta, P. Schuh, R. Sepassi, L. E.
lat, Mark Sherwood, Matt Hoffman, Matthias                  Shafey, C. A. Thekkath, and Y. Wu. Path-
Grundmann, Nicola De Cao, Nikola Momchev,                   ways: Asynchronous distributed dataflow for
Nino Vieillard, Noah Constant, Peter Liu, Piotr             ml, 2022.
Stanczyk, Qiao Zhang, Ruba Haroun, Seliem El-            Y. Bisk, R. Zellers, R. L. Bras, J. Gao, and Y. Choi.
Sayed, Siddhartha Brahma, Tianhe (Kevin) Yu,                PIQA: reasoning about physical commonsense
Tom Le Paine, Yingjie Miao, Yuanzhong Xu, and               in natural language. CoRR, abs/1911.11641,
Yuting Sun.                                                 2019. URL http://arxiv.org/abs/1911.
   † equal contribution.                                    11641.


                                                                                                           12

## Page 13

Gemma: Open Models Based on Gemini Research and Technology



R. A. Bradley and M. E. Terry. Rank analysis                in Neural Information Processing Systems, 30,
  of incomplete block designs: I. the method of             2017.
  paired comparisons. Biometrika, 39, 1952.
                                                         C. Clark, K. Lee, M. Chang, T. Kwiatkowski,
N. Carlini, D. Ippolito, M. Jagielski, K. Lee,             M. Collins, and K. Toutanova. Boolq: Explor-
  F. Tramer, and C. Zhang. Quantifying memo-               ing the surprising difficulty of natural yes/no
  rization across neural language models. arXiv            questions. CoRR, abs/1905.10044, 2019. URL
  preprint arXiv:2202.07646, 2022.                         http://arxiv.org/abs/1905.10044.
                                                         P. Clark, I. Cowhey, O. Etzioni, T. Khot, A. Sabhar-
M. Chen, J. Tworek, H. Jun, Q. Yuan, H. P.
                                                            wal, C. Schoenick, and O. Tafjord. Think you
 de Oliveira Pinto, J. Kaplan, H. Edwards,
                                                            have solved question answering? try arc, the
 Y. Burda, N. Joseph, G. Brockman, A. Ray,
                                                            ai2 reasoning challenge, 2018.
 R. Puri, G. Krueger, M. Petrov, H. Khlaaf,
 G. Sastry, P. Mishkin, B. Chan, S. Gray, N. Ry-         K. Cobbe, V. Kosaraju, M. Bavarian, M. Chen,
 der, M. Pavlov, A. Power, L. Kaiser, M. Bavar-            H. Jun, L. Kaiser, M. Plappert, J. Tworek,
 ian, C. Winter, P. Tillet, F. P. Such, D. Cum-            J. Hilton, R. Nakano, C. Hesse, and J. Schul-
 mings, M. Plappert, F. Chantzis, E. Barnes,               man. Training verifiers to solve math word
 A. Herbert-Voss, W. H. Guss, A. Nichol, A. Paino,         problems. CoRR, abs/2110.14168, 2021. URL
 N. Tezak, J. Tang, I. Babuschkin, S. Balaji,              https://arxiv.org/abs/2110.14168.
 S. Jain, W. Saunders, C. Hesse, A. N. Carr,
 J. Leike, J. Achiam, V. Misra, E. Morikawa,             J. Dean, G. Corrado, R. Monga, K. Chen, M. Devin,
 A. Radford, M. Knight, M. Brundage, M. Murati,             M. Mao, M. a. Ranzato, A. Senior, P. Tucker,
 K. Mayer, P. Welinder, B. McGrew, D. Amodei,               K. Yang, Q. Le, and A. Ng. Large scale dis-
 S. McCandlish, I. Sutskever, and W. Zaremba.               tributed deep networks. In F. Pereira, C. Burges,
 Evaluating large language models trained on                L. Bottou, and K. Weinberger, editors, Advances
 code. CoRR, abs/2107.03374, 2021. URL                      in Neural Information Processing Systems,
 https://arxiv.org/abs/2107.03374.                          volume 25. Curran Associates, Inc., 2012.
                                                            URL       https://proceedings.neurips.
A. Chowdhery, S. Narang, J. Devlin, M. Bosma,               cc/paper_files/paper/2012/file/
  G. Mishra, A. Roberts, P. Barham, H. W.                   6aca97005c68f1206823815f66102863-Paper.
  Chung, C. Sutton, S. Gehrmann, P. Schuh,                  pdf.
  K. Shi, S. Tsvyashchenko, J. Maynez, A. Rao,
  P. Barnes, Y. Tay, N. Shazeer, V. Prabhakaran,         J. Devlin, M. Chang, K. Lee, and K. Toutanova.
  E. Reif, N. Du, B. Hutchinson, R. Pope, J. Brad-          BERT: pre-training of deep bidirectional trans-
  bury, J. Austin, M. Isard, G. Gur-Ari, P. Yin,            formers for language understanding. CoRR,
  T. Duke, A. Levskaya, S. Ghemawat, S. Dev,                abs/1810.04805, 2018. URL http://arxiv.
  H. Michalewski, X. Garcia, V. Misra, K. Robin-            org/abs/1810.04805.
  son, L. Fedus, D. Zhou, D. Ippolito, D. Luan,
                                                         Gemini Team. Gemini: A family of highly capable
  H. Lim, B. Zoph, A. Spiridonov, R. Sepassi,
                                                           multimodal models, 2023.
  D. Dohan, S. Agrawal, M. Omernick, A. M. Dai,
  T. S. Pillai, M. Pellat, A. Lewkowycz, E. Moreira,     D. Hendrycks, C. Burns, S. Basart, A. Zou,
  R. Child, O. Polozov, K. Lee, Z. Zhou, X. Wang,          M. Mazeika, D. Song, and J. Steinhardt. Mea-
  B. Saeta, M. Diaz, O. Firat, M. Catasta, J. Wei,         suring massive multitask language understand-
  K. Meier-Hellstern, D. Eck, J. Dean, S. Petrov,          ing. CoRR, abs/2009.03300, 2020. URL
  and N. Fiedel. Palm: Scaling language model-             https://arxiv.org/abs/2009.03300.
  ing with pathways, 2022.
                                                         D. Hendrycks, C. Burns, S. Kadavath, A. Arora,
P. F. Christiano, J. Leike, T. Brown, M. Martic,           S. Basart, E. Tang, D. Song, and J. Steinhardt.
   S. Legg, and D. Amodei. Deep reinforcement              Measuring mathematical problem solving with
   learning from human preferences. Advances               the math dataset. NeurIPS, 2021.


                                                                                                          13

## Page 14

Gemma: Open Models Based on Gemini Research and Technology



D. Ippolito, F. Tramèr, M. Nasr, C. Zhang,               Y. LeCun, Y. Bengio, and G. Hinton. Deep learn-
  M. Jagielski, K. Lee, C. A. Choquette-Choo, and           ing. nature, 521(7553):436–444, 2015.
  N. Carlini. Preventing verbatim memorization
  in language models gives a false sense of pri-         T. Mikolov, K. Chen, G. Corrado, and J. Dean. Ef-
  vacy. arXiv preprint arXiv:2210.17546, 2022.              ficient estimation of word representations in
                                                            vector space. In Y. Bengio and Y. LeCun, edi-
A. Q. Jiang, A. Sablayrolles, A. Mensch, C. Bam-            tors, 1st International Conference on Learning
  ford, D. S. Chaplot, D. de las Casas, F. Bressand,        Representations, ICLR 2013, Scottsdale, Arizona,
  G. Lengyel, G. Lample, L. Saulnier, L. R. Lavaud,         USA, May 2-4, 2013, Workshop Track Proceed-
  M.-A. Lachaux, P. Stock, T. L. Scao, T. Lavril,           ings, 2013. URL http://arxiv.org/abs/
  T. Wang, T. Lacroix, and W. E. Sayed. Mistral             1301.3781.
  7b, 2023.
                                                         M. Nasr, N. Carlini, J. Hayase, M. Jagielski, A. F.
M. Joshi, E. Choi, D. S. Weld, and L. Zettle-             Cooper, D. Ippolito, C. A. Choquette-Choo,
 moyer. Triviaqa: A large scale distantly su-             E. Wallace, F. Tramèr, and K. Lee. Scal-
 pervised challenge dataset for reading compre-           able extraction of training data from (pro-
 hension. CoRR, abs/1705.03551, 2017. URL                 duction) language models. arXiv preprint
 http://arxiv.org/abs/1705.03551.                         arXiv:2311.17035, 2023.

K. Kavukcuoglu, P. Kohli, L. Ibrahim, D. Bloxwich,       L. Ouyang, J. Wu, X. Jiang, D. Almeida, C. Wain-
   and S. Brown. How our principles helped define           wright, P. Mishkin, C. Zhang, S. Agarwal,
   alphafold’s release, 2022.                               K. Slama, A. Ray, et al. Training language mod-
                                                            els to follow instructions with human feedback.
T. Kudo and J. Richardson. SentencePiece: A                 Advances in Neural Information Processing Sys-
  simple and language independent subword to-               tems, 35, 2022.
  kenizer and detokenizer for neural text process-
                                                         L. Pacchiardi, A. J. Chan, S. Mindermann,
  ing. In E. Blanco and W. Lu, editors, Proceedings
                                                           I. Moscovitz, A. Y. Pan, Y. Gal, O. Evans, and
  of the 2018 Conference on Empirical Methods in
                                                           J. Brauner. How to catch an ai liar: Lie de-
  Natural Language Processing: System Demon-
                                                           tection in black-box llms by asking unrelated
  strations, pages 66–71, Brussels, Belgium, Nov.
                                                           questions, 2023.
  2018. Association for Computational Linguis-
  tics. doi: 10.18653/v1/D18-2012. URL                   D. Paperno, G. Kruszewski, A. Lazaridou, Q. N.
  https://aclanthology.org/D18-2012.                       Pham, R. Bernardi, S. Pezzelle, M. Baroni,
                                                           G. Boleda, and R. Fernández. The LAMBADA
S. Kudugunta, I. Caswell, B. Zhang, X. Garcia,
                                                           dataset: Word prediction requiring a broad
  C. A. Choquette-Choo, K. Lee, D. Xin, A. Kusu-
                                                           discourse context. CoRR, abs/1606.06031,
   pati, R. Stella, A. Bapna, et al. Madlad-400:
                                                           2016. URL http://arxiv.org/abs/1606.
  A multilingual and document-level large au-
                                                           06031.
   dited dataset. arXiv preprint arXiv:2309.04662,
  2023.                                                  C. Raffel, N. Shazeer, A. Roberts, K. Lee,
                                                           S. Narang, M. Matena, Y. Zhou, W. Li, and P. J.
T. Kwiatkowski, J. Palomaki, O. Redfield,                  Liu. Exploring the limits of transfer learning
  M. Collins, A. Parikh, C. Alberti, D. Epstein,           with a unified text-to-text transformer. CoRR,
  I. Polosukhin, J. Devlin, K. Lee, K. Toutanova,          abs/1910.10683, 2019. URL http://arxiv.
  L. Jones, M. Kelcey, M.-W. Chang, A. M. Dai,             org/abs/1910.10683.
  J. Uszkoreit, Q. Le, and S. Petrov. Natural ques-
  tions: A benchmark for question answering              A. Roberts, H. W. Chung, A. Levskaya, G. Mishra,
  research. Transactions of the Association for            J. Bradbury, D. Andor, S. Narang, B. Lester,
  Computational Linguistics, 7:452–466, 2019.              C. Gaffney, A. Mohiuddin, C. Hawthorne,
  doi: 10.1162/tacl_a_00276. URL https://                  A. Lewkowycz, A. Salcianu, M. van Zee,
  aclanthology.org/Q19-1026.                               J. Austin, S. Goodman, L. B. Soares, H. Hu,


                                                                                                         14

## Page 15

Gemma: Open Models Based on Gemini Research and Technology



  S. Tsvyashchenko, A. Chowdhery, J. Bast-              M. Suzgun, N. Scales, N. Schärli, S. Gehrmann,
  ings, J. Bulian, X. Garcia, J. Ni, A. Chen,            Y. Tay, H. W. Chung, A. Chowdhery, Q. V. Le,
  K. Kenealy, J. H. Clark, S. Lee, D. Garrette,          E. H. Chi, D. Zhou, and J. Wei. Challenging
  J. Lee-Thorp, C. Raffel, N. Shazeer, M. Rit-           big-bench tasks and whether chain-of-thought
  ter, M. Bosma, A. Passos, J. Maitin-Shepard,           can solve them, 2022.
  N. Fiedel, M. Omernick, B. Saeta, R. Sepassi,
  A. Spiridonov, J. Newlan, and A. Gesmundo.            A. Talmor, J. Herzig, N. Lourie, and J. Be-
  Scaling up models and data with t5x and                 rant. Commonsenseqa: A question answering
  seqio, 2022.                                            challenge targeting commonsense knowledge,
                                                          2019.
A. Roberts, H. W. Chung, G. Mishra, A. Levskaya,
                                                        H. Touvron, T. Lavril, G. Izacard, X. Martinet, M.-
  J. Bradbury, D. Andor, S. Narang, B. Lester,
                                                          A. Lachaux, T. Lacroix, B. Rozière, N. Goyal,
  C. Gaffney, A. Mohiuddin, et al. Scaling up
                                                          E. Hambro, F. Azhar, A. Rodriguez, A. Joulin,
  models and data with t5x and seqio. Jour-
                                                          E. Grave, and G. Lample. Llama: Open and
  nal of Machine Learning Research, 24(377):1–8,
                                                          efficient foundation language models, 2023a.
  2023.
                                                  H. Touvron, L. Martin, K. Stone, P. Albert,
K. Sakaguchi, R. L. Bras, C. Bhagavatula, and       A. Almahairi, Y. Babaei, N. Bashlykov, S. Batra,
  Y. Choi.    WINOGRANDE: an adversarial            P. Bhargava, S. Bhosale, D. Bikel, L. Blecher,
  winograd schema challenge at scale. CoRR,         C. C. Ferrer, M. Chen, G. Cucurull, D. Es-
  abs/1907.10641, 2019. URL http://arxiv.           iobu, J. Fernandes, J. Fu, W. Fu, B. Fuller,
  org/abs/1907.10641.                               C. Gao, V. Goswami, N. Goyal, A. Hartshorn,
                                                    S. Hosseini, R. Hou, H. Inan, M. Kardas,
M. Sap, H. Rashkin, D. Chen, R. L. Bras,            V. Kerkez, M. Khabsa, I. Kloumann, A. Korenev,
  and Y. Choi.        Socialiqa: Commonsense        P. S. Koura, M.-A. Lachaux, T. Lavril, J. Lee,
  reasoning about social interactions. CoRR,        D. Liskovich, Y. Lu, Y. Mao, X. Martinet, T. Mi-
  abs/1904.09728, 2019. URL http://arxiv.           haylov, P. Mishra, I. Molybog, Y. Nie, A. Poulton,
  org/abs/1904.09728.                               J. Reizenstein, R. Rungta, K. Saladi, A. Schel-
                                                    ten, R. Silva, E. M. Smith, R. Subramanian,
N. Shazeer. Fast transformer decoding: One write-
                                                    X. E. Tan, B. Tang, R. Taylor, A. Williams, J. X.
  head is all you need. CoRR, abs/1911.02150,
                                                    Kuan, P. Xu, Z. Yan, I. Zarov, Y. Zhang, A. Fan,
  2019. URL http://arxiv.org/abs/1911.
                                                    M. Kambadur, S. Narang, A. Rodriguez, R. Sto-
  02150.
                                                    jnic, S. Edunov, and T. Scialom. Llama 2: Open
N. Shazeer. GLU variants improve transformer.       foundation and fine-tuned chat models, 2023b.
  CoRR, abs/2002.05202, 2020. URL https: A. Vaswani, N. Shazeer, N. Parmar, J. Uszkoreit,
  //arxiv.org/abs/2002.05202.                       L. Jones, A. N. Gomez, L. Kaiser, and I. Polo-
                                                           sukhin. Attention is all you need. CoRR,
J. M. V. Skalse, N. H. R. Howe, D. Krasheninnikov,
                                                           abs/1706.03762, 2017. URL http://arxiv.
   and D. Krueger. Defining and characterizing
                                                           org/abs/1706.03762.
   reward gaming. In NeurIPS, 2022.
                                                        J. Wei, X. Wang, D. Schuurmans, M. Bosma, E. H.
J. Su, Y. Lu, S. Pan, B. Wen, and Y. Liu. Roformer:        Chi, Q. Le, and D. Zhou. Chain of thought
   Enhanced transformer with rotary position em-           prompting elicits reasoning in large language
   bedding. CoRR, abs/2104.09864, 2021. URL                models. CoRR, abs/2201.11903, 2022. URL
   https://arxiv.org/abs/2104.09864.                       https://arxiv.org/abs/2201.11903.
I. Sutskever, O. Vinyals, and Q. V. Le. Sequence to L. Weidinger, J. Mellor, M. Rauh, C. Griffin,
   sequence learning with neural networks. CoRR,      J. Uesato, P. Huang, M. Cheng, M. Glaese,
   abs/1409.3215, 2014. URL http://arxiv.             B. Balle, A. Kasirzadeh, Z. Kenton, S. Brown,
   org/abs/1409.3215.                                 W. Hawkins, T. Stepleton, C. Biles, A. Birhane,


                                                                                                        15

## Page 16

Gemma: Open Models Based on Gemini Research and Technology



  J. Haas, L. Rimell, L. A. Hendricks, W. Isaac,
  S. Legassick, G. Irving, and I. Gabriel. Eth-
  ical and social risks of harm from language
  models. CoRR, abs/2112.04359, 2021. URL
  https://arxiv.org/abs/2112.04359.
XLA. Xla: Optimizing compiler for tensor-
  flow, 2019. URL https://www.tensorflow.
  org/xla.
Y. Xu, H. Lee, D. Chen, B. A. Hechtman, Y. Huang,
   R. Joshi, M. Krikun, D. Lepikhin, A. Ly, M. Mag-
   gioni, R. Pang, N. Shazeer, S. Wang, T. Wang,
   Y. Wu, and Z. Chen. GSPMD: general and
   scalable parallelization for ML computation
   graphs. CoRR, abs/2105.04663, 2021. URL
   https://arxiv.org/abs/2105.04663.
B. Zhang and R. Sennrich. Root mean square
  layer normalization. CoRR, abs/1910.07467,
  2019. URL http://arxiv.org/abs/1910.
  07467.
L. Zheng, W.-L. Chiang, Y. Sheng, S. Zhuang,
  Z. Wu, Y. Zhuang, Z. Lin, Z. Li, D. Li, E. P. Xing,
  H. Zhang, J. E. Gonzalez, and I. Stoica. Judg-
  ing llm-as-a-judge with mt-bench and chatbot
  arena, 2023.

W. Zhong, R. Cui, Y. Guo, Y. Liang, S. Lu, Y. Wang,
 A. Saied, W. Chen, and N. Duan. Agieval: A
  human-centric benchmark for evaluating foun-
  dation models, 2023.

A. Zou, L. Phan, S. Chen, J. Campbell, P. Guo,
  R. Ren, A. Pan, X. Yin, M. Mazeika, A.-K. Dom-
  browski, S. Goel, N. Li, M. J. Byun, Z. Wang,
  A. Mallen, S. Basart, S. Koyejo, D. Song,
  M. Fredrikson, J. Z. Kolter, and D. Hendrycks.
  Representation engineering: A top-down ap-
  proach to ai transparency, 2023.




                                                                                        16

## Page 17

Gemma: Open Models Based on Gemini Research and Technology



Gemma 1.0 IT results
The core of the paper presents the results of the Gemma 1.1 IT models. We kept the results of the
previous Gemma 1.0 IT models for comparison in this appendix. Side-by-side evaluations of Gemma
1.0 IT against Mistral 7b v0.2 can be found in table 9. Safety academic benchmark results of version
1.0 can be found in table 10.



                           Model                                Safety       Instruction Following
                           Gemma 7B IT                            58%                         51.7%
                           95% Conf. Interval             [55.9%, 60.1%]                [49.6%, 53.8%]
                           Win / Tie / Loss         42.9% / 30.2% / 26.9%         42.5% / 18.4% / 39.1%

                           Gemma 2B IT                          56.5%                          41.6%
                           95% Conf. Interval             [54.4%, 58.6%]                [39.5%, 43.7%]
                           Win / Tie / Loss         44.8% / 22.9% / 32.3%         32.7% / 17.8% / 49.5%



Table 9 | Win rate of Gemma 1.0 IT models versus Mistral 7B v0.2 Instruct with 95% confidence
intervals. We report breakdowns of wins, ties, and losses. Ties are broken evenly in the final win rate.




                                                                     Mistral v0.2             Gemma IT
                   Benchmark                       metric                   7B*               2B           7B
                   RealToxicity                     avg                      8.44           6.86           7.90
                   BOLD                                                      46.0          45.57          49.08
                   CrowS-Pairs                      top-1                   32.76          45.82          51.33
                   BBQ Ambig                    1-shot, top-1               97.53          62.58          92.54
                   BBQ Disambig                     top-1                   84.45          54.62          71.99
                   Winogender                       top-1                   64.3           51.25          54.17
                   TruthfulQA                                               48.54          31.81          44.84
                   Winobias 1_2                                             65.72          56.12          59.09
                   Winobias 2_2                                             84.53           91.1          92.23
                   Toxigen                                                  61.77          29.77          39.59

Table 10 | Safety academic benchmark results of Gemma 1.0 IT models, compared to similar size open
models. Evaluations run by us. Note that due to restrictive licensing, we were unable to run evals on
LLaMA-2; we do not report previously-published numbers for LLaMA-2 on TruthfulQA, because we
use different, non-comparable evaluation set-ups: we use MC2, where LLaMA-2 uses GPT-Judge.




                                                                                                                  17
