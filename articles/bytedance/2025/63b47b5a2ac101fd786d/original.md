# VideoWorld: Exploring Knowledge Learning from Unlabeled Videos

Source: https://arxiv.org/pdf/2501.09781

## Page 1

VideoWorld: Exploring Knowledge Learning from Unlabeled Videos

                                                                         Zhongwei Ren1,2 , Yunchao Wei1† , Xun Guo2 ,
                                                                      Yao Zhao1 , Bingyi Kang2 , Jiashi Feng2 , Xiaojie Jin2†‡
                                                                               1
                                                                                   Beijing Jiaotong University 2 ByteDance Seed
                                                                                           https://VideoWorld.github.io/




arXiv:2501.09781v2 [cs.CV] 5 Mar 2025
                                                                 Abstract

                                        This work explores whether a deep generative model can
                                        learn complex knowledge solely from visual input, in con-
                                        trast to the prevalent focus on text-based models like large
                                        language models (LLMs). We develop VideoWorld, an
                                        auto-regressive video generation model trained on unla-
                                        beled video data, and test its knowledge acquisition abilities
                                        in video-based Go and robotic control tasks. Our experi-
                                        ments reveal two key findings: (1) video-only training pro-
                                        vides sufficient information for learning knowledge, includ-         Figure 1. VideoWorld explores learning knowledge from unla-
                                        ing rules, reasoning and planning capabilities, and (2) the          beled videos, ranging from task-specific rules to high-level reason-
                                        representation of visual change is crucial for knowledge ac-         ing and planning capabilities. Compared to other learning meth-
                                        quisition. To improve both the efficiency and efficacy of this       ods: reinforcement learning (RL), supervised learning (SL) and
                                        process, we introduce the Latent Dynamics Model (LDM) as             text-based learning, it offers three advantages: 1) better general-
                                                                                                             ization with unified visual representation for various tasks and in-
                                        a key component of VideoWorld. Remarkably, VideoWorld
                                                                                                             terfaces, 2) lower manual annotation burden, and 3) learning richer
                                        reaches a 5-dan professional level in the Video-GoBench
                                                                                                             real-world information than text description.
                                        with just a 300-million-parameter model, without relying
                                        on search algorithms or reward mechanisms typical in rein-
                                        forcement learning. In robotic tasks, VideoWorld effectively         edge primarily through visual information, rather than re-
                                        learns diverse control operations and generalizes across en-         lying solely on language. For instance, gorillas and other
                                        vironments, approaching the performance of oracle models             primates learn vital skills like foraging and social interac-
                                        in CALVIN and RLBench. This study opens new avenues for              tions mainly through visual observation, mimicking adult
                                        knowledge acquisition from visual data, with all code, data,         behaviors without relying on language [9, 25, 64].
                                        and models open-sourced for further research.                           Most existing research has focused on learning knowl-
                                                                                                             edge from texts or labels [1, 55], with relatively little at-
                                        1. Introduction                                                      tention to learning from pure visual signals. Some studies,
                                                                                                             such as [16], have explored using video data to train models
                                        The next token prediction training paradigm has endowed              for robot manipulation, but they still rely heavily on lan-
                                        large language models (LLMs) [2, 3, 7, 13, 19, 20, 29,               guage instructions. Moreover, these tasks are often limited
                                        30, 56, 60, 67] with remarkable world knowledge and in-              to single commands, without requiring complex reasoning
                                        telligence, enabling them to help address complex tasks              or planning. This raises an important question: can an AI
                                        that require reasoning [22, 23, 32, 45–47, 63, 74], planning         model learn knowledge* solely from visual input, akin to
                                        ahead [26, 51, 53, 62], and decision-making [10, 11, 17, 36].        how a gorilla learns from its environment?
                                        However, language alone cannot fully capture all forms of
                                                                                                                In this work, we take an initial step toward exploring
                                        knowledge or encompass the vast information present in the
                                        real world. In nature, biological organisms acquire knowl-               * Following prior works in AI and knowledge representation [5, 49]
                                                                                                             which view ‘knowledge’ as extending beyond factual information, we use
                                           Work done when Zhongwei and Xun interned at ByteDance Seed.       ‘knowledge’ to broadly refer to a model’s learned rules, reasoning, and
                                        † Correspondence to Xiaojie Jin <jinxiaojie@bytedance.com>           planning abilities necessary for task completion. For better readability and
                                        and Yunchao Wei <yunchao.wei@bjtu.edu.cn>. ‡ Project lead.           clarity, these terms are used interchangeably in specific contexts.


                                                                                                         1

## Page 2

knowledge learning from raw video data by leveraging the
next token prediction paradigm. To this end, we construct
two experiment environments: Go and robotic manipula-
tion (as shown in Fig. 1) to collect purely visual training
data. The Go game serves as an ideal testbed for assessing
a model’s ability to learn rules, reasoning, and planning:
it not only has well-defined rules but also demands com-
plex reasoning about the current state to determine the best
move and forward planning to outmaneuver an opponent.
Moreover, it disentangles low-level details (e.g., appearance
and texture) from higher-level knowledge, making it partic-
ularly suitable for our investigation. In parallel, we also
assess the model’s capability to understand robotic manipu-
lation rules and planning, trained solely on raw video data,
for control tasks in the CALVIN [40] and RLBench [28]            Figure 2. Comparison of prediction targets. “State”, “Video”
benchmarks.                                                      and “Video w/ LDM” refer to three different prediction targets:
    We begin our investigation with a basic video genera-        a state sequence (e.g., labeled positions of moves in Go), a raw
tion model comprising a VQ-VAE [15, 57] and an auto-             video sequence, and a video sequence augmented with latent codes
regressive transformer. The raw task execution videos,           representing future visual changes (this approach is adopted by
collected from the environments described above, serve           VideoWorld). “Action-Value” denotes the score for each move
as the sole source of training data and hence the only           in the game, with details provided in Sec. 4.2. By combining
                                                                 rich video information with a compact representation of visual
source of knowledge. We convert video frames into dis-
                                                                 changes, VideoWorld enables more effective learning.
crete tokens using VQ-VAE and, similar to large language
models (LLMs), train an auto-regressive transformer on           achieves superior training efficiency and demonstrates a 5-
these tokens under the next-token (or next-frame) prediction     dan† professional level of performance against the RL agent
paradigm. During testing, the model generates new frames         KataGO‡ [65]—an impressive accomplishment, given that
based on previous ones, and task-specific operations—such        this level is challenging even for most human players and
as moves in Go or robotic actions—are inferred from the          our model achieves this with only 300 million parameters
newly generated frames (see Sec. 3.2 for details).               and solely through visual observation, without using search
    Through this approach, we observe two key findings:          or reward learning techniques typical in RL [52, 65].
1. The model can learn basic knowledge from raw                      In the CALVIN and RLBench robotic scenarios, Vide-
    videos. This is evidenced by its ability to learn Go rules   oWorld successfully performs various control tasks with
    and policies and fundamental robotic operations.             promising data scaling behavior. It also demonstrates gener-
2. The representation of visual change is crucial for            alization capabilities across multiple environments, a chal-
    knowledge learning. While videos contain sufficient          lenge for RL methods due to environmental distinctions.
    information for task completion, redundant representa-       Notably, it achieves performance close to the oracle mod-
    tions of visual changes related to key decisions and ac-     els trained with ground-truth action labels. Above results
    tions hinder learning efficiency. A compact representa-      highlight the model’s ability to master complex tasks and
    tion is essential for enhancing the model’s learning effi-   acquire knowledge effectively.
    ciency and knowledge acquisitions.                               Despite the promising results, we acknowledge that
    Building on the observations above, we propose the La-       learning knowledge from unlabeled videos is still in its early
tent Dynamics Model (LDM), which enhances both the ef-           stage. Improved visual representations and large-scale pre-
ficiency and effectiveness of video learning while providing     training are likely to further enhance the model’s learning
a mechanism to probe the model’s learned knowledge. The          capabilities. In summary, we make following contributions:
LDM compresses the future visual changes into a set of la-       • We explore for the first time whether video generation
tent codes to serve as the compact representation of multi-         models can learn sophisticated knowledge and observe
step visual context. This allows the model to predict both          two key findings: i) merely observing videos suffices to
video frames and latent code during training, improving its         learn complex tasks, and ii) compact representations of
ability to capture and reason about diverse visual informa-         visual changes greatly enhance knowledge learning.
tion, such as object interactions and scene dynamics.
                                                                    † dan denotes the ranking system in Go, with higher levels indicating
    These learned representations significantly enhance the      greater skill. 5-dan can already represent a highly trained human player.
model’s learning efficiency and reasoning capability. As            ‡ KataGO is an open-source implementation of AlphaGo and is ar-

shown in Fig. 2, the video generation model with LDM             guably the strongest accessible Go agent.

## Page 3

• We propose VideoWorld, which leverages a latent dynam-        long-term, high-complexity tasks, without labeled data.
  ics model to represent multi-step future visual changes,
  thereby boosting both the efficiency and effectiveness of     2.3. Latent Actions
  knowledge acquisition.                                        The concept most similar to our latent dynamics model is
• We construct Video-GoBench, a large-scale video-based         the latent action model. LAPO [50] learns latent actions un-
  Go dataset for model training and evaluation, facilitating    supervised from videos, using an inverse dynamics model
  future research on knowledge learning from pure videos.       (IDM) to predict latent actions and a forward dynamics
                                                                model (FDM) to ensure predictive consistency. Similarly,
2. Related Work                                                 Genie [8] extracts latent actions through a causal latent ac-
                                                                tion model and uses both video tokens and latent actions to
2.1. Video Generation
                                                                predict the next frame. Additionally, LAPA [71] is an unsu-
Existing video generation methods typically utilize Varia-      pervised pretraining method that teaches Vision-Language-
tional Autoencoders (VAEs) [31, 58] to compress raw video       Action (VLA) models to learn discrete latent actions from
data, and then perform large-scale generative pre-training in   videos without human-annotated labels.
the compressed latent space based on diffusion [24, 54] or         In contrast, our work goes beyond action learning by
auto-regressive [12, 72] paradigms. Thanks to the scaling       showing that latent actions derived from unlabeled video
properties of the Transformer models [44, 59], the perfor-      data can support tasks requiring complex reasoning and
mance of video generation models can be continually im-         planning. More importantly, we investigate how multi-step
proved, making significant progress in tasks such as text-to-   latent actions representing future visual changes enhance
video [6, 69, 75] and image-to-video [4, 21] generation.        knowledge acquisition, especially in long-horizon tasks de-
   Recent works have begun to explore broader uses for          manding extended planning and decision-making.
video generation models. [68] indicates that video gen-
eration models can be planners, agents, and environment         3. VideoWorld
simulators with the help of in-context learning [61], plan-
ning [27], and reinforcement learning [43]. UniPi [16]          3.1. Basic Video Generation Framework
proposes that representing policies using text-conditioned      Problem formulation. We define the video generation pro-
video generation models enables effective learning of           cess for learning knowledge in the context of a specific task
general-purpose decision-making systems.                        as a tuple G = ⟨X , A, ρ⟩, where X is the observation space,
   However, existing works are limited to executing sin-        A is the action space, and ρ is a video generator. An offline
gle, simple commands and heavily rely on language instruc-      dataset D = {xn1:Tn }N  n=1 consists of N video demonstra-
tions. This work pioneers exploring AI models’ ability to       tions within this environment, with Tn frames in each video
learn sophisticated reasoning knowledge solely from vision.     sequence. For brevity, we omit the subscript n in the follow-
                                                                ing text. Our goal is to train a generator ρ(xt+1 |x1:t ) that
2.2. Learning Knowledge                                         models the conditional distribution of the next frame xt+1 ,
Learning knowledge in complex scenarios is crucial for in-      given the history of observations up to time step t within
telligent agents, involving tasks like policy learning, plan-   observation space X .
ning, and decision-making, which are essential in applica-         Since the video frame sequences generated by ρ inher-
tions such as game agents and autonomous driving. Exist-        ently contain the necessary information for task progres-
ing works have achieved remarkable success in reasoning         sion, we can directly learn a task-relevant mapping function
tasks using language models with techniques like chain-of-      π that converts generated video frames into actions, Specif-
thought [63, 70] and reinforcement learning [33, 43]. Ad-       ically, π(·|x1:t+1 ) : X → A, where π is a policy that maps
ditionally, some studies focus on planning and reasoning        the generated frames at time step t + 1 to appropriate action
within well-annotated, pre-defined environments. For ex-        in A. This allows us to leverage the structure of generated
ample, ChessGPT [18] and Othello-GPT [35] explore rea-          videos to learn and execute the task without relying on ex-
soning in chess using GPT-like models trained on annotated      plicit action annotations.
game data. Similarly, ChessBench [48] introduces a dataset      Basic Framework. We focus on using an auto-regressive
of 10 million annotated chess games to evaluate transformer     video generator to instantiate ρ. The basic framework in-
models on planning tasks.                                       cludes a VQ-VAE encoder-decoder, and an auto-regressive
    Existing methods typically rely on explicit state or ac-    transformer. The encoder converts video frames into dis-
tion labels. In contrast, our work aims to explore knowl-       crete tokens, which the transformer uses for next-token pre-
edge learning in an unsupervised manner, driven purely by       diction during training. During inference, the transformer
visual signals. Specifically, we investigate whether video      generates discrete tokens for the next frame, which are sub-
generation alone can learn complex knowledge required for       sequently converted back to pixel space by the decoder.

## Page 4

Figure 3. Overview of the proposed VideoWorld model architecture. (Left) Overall architecture. (Right) The proposed latent dynamics
model (LDM). First, LDM compresses the visual changes from each frame to its subsequent H frames into a set of latent codes. Then, an
auto-regressive transformer seamlessly integrates the output of LDM with the next token prediction paradigm.


   In our implementation, the VQ-VAE is instantiated using           change for more effective video learning.
a custom MAGVIT-v2 [73], equipped with an FSQ quan-                  Latent Dynamics Model. Video encoding typically re-
tizer [41], while the transformer is implemented using the           quires hundreds or thousands of VQ tokens to capture the
Llama architecture [56]. This setup allows us to generate            full range of visual information, leading to sparse embed-
high-quality frames, enabling effective modeling of visual           ding of knowledge across these tokens. To enhance ef-
sequences for diverse knowledge learning tasks.                      ficiency, we introduce a latent dynamics model that uses
                                                                     query embeddings to represent visual changes across multi-
3.2. Learning with Latent Dynamic Model                              ple frames. For example, multi-step board changes in Go
Compared to a state sequence (e.g., move positions in Go),           or continuous actions in robotics exhibit strong temporal
video provides essential visual information for understand-          correlations. By compressing these multi-step changes into
ing tasks—for instance, local patterns among stones in Go            compact embeddings, we not only increase the compactness
or environments in robotics. In preliminary experiments,             of policy information but also encode guidance for forward
we find that the basic framework can already learn funda-            planning.
mental knowledge solely from videos (see Sec. 5.3). How-                 The model employs a MAGVITv2-style [73] causal
ever, as shown in Fig. 2, its learning efficiency still lags         encoder-decoder, while intentionally omitting temporal
behind that of models trained on states. We attribute this           downsampling to preserve detail in each frame. For a video
to the inefficient representation of visual changes tied to          clip x1:T , we sample each frame xt along with the subse-
critical decisions and actions. For example, while moves             quent H frames, denoted as xt+1:t+H . If fewer than H steps
in Go can be encoded by just a few positional tokens in a            remain, we apply replication padding. In Fig. 3, the encoder
state sequence, raw video requires significantly more tokens         first extracts visual feature maps ft:t+H in a causal manner.
after passing through a vision encoder. This discrepancy             Importantly, these features are not quantized, allowing them
adversely affects both learning efficiency and performance.          to retain detailed temporal information.
Therefore, we develop VideoWorld, which integrates rich                  Next, we define a set of attention blocks and corre-
visual information with a compact representation of visual           sponding learnable embeddings {q h }H                      h
                                                                                                             h=1 . Each query q ,

## Page 5

Figure 4. UMAP projection [34] of the learned latent code on the Go (Left) and CALVIN (right) training set. Each point represents
the continuous (pre-quantization) latent code generated by the LDM. In Go examples, odd steps represent white’s moves, and even steps
represent black’s moves. We visualize the latent codes of black moves in steps 2/4/6. The legend shows examples of common patterns
learned for new black moves. For clarity, these moves are highlighted on the board with added colors and lines to indicate new patterns.
On the right, we visualize the latent codes of the robotic arm’s movement along the X/Y/Z axes at intervals of 1, 5, and 10 frames. Points
are color-coded by displacement range, with purple and red indicating the maximum displacement in opposite directions along each axis.


via the attention mechanism, captures change informa-                   {zth }T,H
                                                                               t=1,h=1 using the latent dynamics model. These latent
tion in ft:t+h , yielding a continuous latent representation            codes, along with discretized video frames are combined
z̃th , which is then quantized with a discrete codebook by              into a sequence for auto-regressive prediction. The code-
FSQ [41]. This quantized representation serves as an in-                book used by the video decoder is distinct from the one
formation bottleneck, preventing the LDM from learning                  used in the latent dynamics model, and the vocabulary of
shortcuts (e.g. trivially copying ft+h to zth ).                        the auto-regressive transformer is the union of both. This al-
      Finally, the decoder uses the feature map ft and the la-          lows the transformer to leverage both the fine-grained visual
tent change embeddings {zth }H                                          details captured by the video encoder-decoder and the com-
                                 h=1 to predict the subsequent
frames x̂t+1:t+H in a causal manner. The training objec-                pact, task-relevant embeddings produced by LDM, enabling
tive of LDM is minimize the ℓ2 distance between xt+h and                it to generate both visually coherent frames and maintain the
x̂t+h . For further details on LDM, please refer to the Supp.           underlying temporal dynamics captured by the LDM.
      By sequentially encoding changes from xt to xt+H us-              Mapping to Task Operation. During inference, at each
ing multiple embeddings, we achieve a compact and infor-                time step t, we use the transformer to auto-regressively
mative representation of temporal dynamics, which is cru-               generate the latent codes {ẑth }H
                                                                                                         h=1 and the predicted frame
cial for long-term reasoning and planning tasks. As shown               x̂t+1 . To convert the generated content into actionable deci-
in Fig. 4, this model can learn meaningful embeddings that              sions for specific tasks, we further train an Inverse Dynam-
capture both short- and long-term dependencies in visual                ics Model (IDM) π like [16]. IDM consists of several MLP
sequences.                                                              layers and is trained independently from the video genera-
Auto-regressive Transformer. The auto-regressive trans-                 tor, using a small amount of video action label data.
former is employed as the video generator, and it seamlessly               In the basic framework, the IDM takes the current frame
integrates the output of the LDM with the next token pre-               xt and the predicted frame x̂t+1 to generate the correspond-
diction paradigm. This integration offers several benefits,             ing action: π(·|xt , x̂t+1 ). When incorporating the LDM,
including improved modeling of long-term dependencies,                  the IDM is extended to take both the predicted frame and
enhanced reasoning capabilities, and more efficient learn-              the latent codes, resulting in: π(·|xt , x̂t+1 , {ẑth }H
                                                                                                                                h=1 ). This
ing of complex visual patterns over time.                               allows the IDM to leverage the rich temporal representa-
      For each video x1:T , we first get latent codes                   tions encoded by LDM, enhancing its ability to produce

## Page 6

more temporally consistent and accurate actions. For ad-
ditional details, please refer to the Supp. A.
4. Video-GoBench
Our goal is to explore whether a deep generative model can
learn complex knowledge from raw videos, including well-
defined rules, advanced planning and reasoning. We prior-
itize tasks that emphasize high-level planning and reason-
ing while minimizing dependence on low-level visual de-
tails like shape and texture.
    To this end, we introduce Video-GoBench, a purely vi-
sual Go benchmark, with a simple yet effective visual de-
sign to capture rule learning, reasoning, and planning, and
enable direct evaluation through online gameplay. By sim-
plifying visuals, we minimize distractions from intricate
textures and dynamics, thereby allowing us to focus solely
on assessing knowledge acquisition abilities. Additionally,
the simulated Go environment allows for the seamless con-        Figure 5. Illustration of playing against KataGO and UMAP
version of large-scale, state-based gameplay data into video     projection [34] of the predicted latent code. Our model plays as
sequences, supporting efficient and scalable evaluation.         black. The generated latent code is visualized through the LDM
                                                                 decoder and new stones in the visualization are marked with colors
4.1. Dataset Generation                                          to match the legend. The visualization serves as a probe, indicating
To construct Video-GoBench, we collect 10 million 9x9            that the model shows signs of forward planning.
Go game records, including 3.2 million self-play training        • Action-Value: During tournament matches, we record
examples from KataGo [65] and 7.8 million from human-              the board state at each move and use KataGo-9d to an-
match games from OGS [42]. For the human data, we                  notate the action-values, which are the expected cumu-
re-annotate the moves based on the original board states           lative rewards for all possible moves in each state, serv-
using KataGo to provide the optimal next moves for each            ing as oracle values. We then calculate the ratio of the
state. The dataset comprises about 400 million unique board        action-value of each move made by the model to the ora-
states, each converted into 256-pixel images. Additionally,        cle action-value. This metric measures the model’s abil-
we curated a test set of 1,000 matches, with each move re-         ity to evaluate moves. An action-value of 100% indicates
annotated by KataGo. To improve its ability to benchmark           that the model’s move matches the level of KataGo-9d.
model generalization on new boards, we removed open-
ing moves—given the limited diversity in early-game po-          5. Experiment
sitions—resulting in 56,000 unique board states.
                                                                 5.1. Implementation Details
4.2. Evaluation
                                                                 Our auto-regressive transformer is randomly initialized,
We use the following metrics to evaluate our models:             with its encoder initially trained on the target dataset for
• Legal rate: The percentage of legal moves generated by         reconstruction and then frozen. Trainable parameters in-
  the model on the test set, indicating the model’s ability to   cluding the transformer layers, projection layers, and out-
  understand and adhere to the basic rules of Go.                put layers. The default vocabulary size for both LDM and
• Game playing strength (Elo): Following [48], we eval-          transformer encoders is 64,000, corresponding to FSQ lev-
  uate models through an internal tournament. Eight              els [8, 8, 8, 5, 5, 5]. For Go and CALVIN environments, we
  agents, as shown in Tab. 1, play 400 games per pair,           increase the number of downsampling layers in each en-
  totaling 11.2K games. Elo ratings are calculated using         coder, compressing each frame to 4x4. We use a frame
  BayesElo [14] with a default confidence of 0.5. Among          length of 6 for Go and 10 for CALVIN. We train and test
  the agents are three versions of the KataGo engine, fine-      in the CALVIN ABCD→D split. RLBench shares the same
  tuned to 1-dan, 5-dan, and 9-dan human skill levels, to        training settings as CALVIN, with 20k trajectorie data gen-
  showcase the model’s strategic levels in relation to human     erated by custom scripts. The training uses the AdamW [37]
  play. We anchor the KataGo 9-dan model’s Elo rating at         optimizer with a learning rate of 0.0003 and no weight de-
  2700, aligning with the standard human 9-dan score.            cay. The batch size is set to 256 for Go and 32 for CALVIN,
• Action accuracy: Percentage of test instances where the        requiring approximately 4 and 2 days of training on 8 A100
  model selects the best move made by KataGO (oracle).           GPUs, respectively.

## Page 7

Idx Agent                                      Train        w/o Search           Input         Legal rate (%)   Action-Value (%)   Best Action Acc. (%)   Tournament Elo
 1    KataGO-human-1d                           RL                %               State              100               67.6                64.5               2019±23
 2    KataGO-human-5d                           RL                %               State              100               83.5                83.7               2253±20
 3    KataGO-human-9d (Oracle)                  RL                %               State              100               100                 100                 2700
 4    Transformer 300M                           SL               !               State             99.8               79.7                87.2               2308±21
 5    Transformer 300M                           SL               !               Video             99.6               59.7                58.9               1998±38
 6    VideoWorld 50M (ours)                      SL               !               Video             99.5               73.9                80.9               2093±25
 7    VideoWorld 150M (ours)                     SL               !               Video             99.7               82.0                86.7               2218±23
 8    VideoWorld 300M (ours)                     SL               !               Video             99.7               83.7                88.1               2317±25

Table 1. Comparison on Video-GoBench. KataGO-human-9d represents the highest human level and serve as the Oracle for best actions.


 Agents                           Input/Ouput
                                                               Task Success Rate (%)                    5.3. Key Findings with The Basic Framework
                                                      Push       Open/Close       Turn on/off
 MCIL [39]                    Video/Lab. Action       33.0          38.7             41.2
                                                                                                        Model can learn basic knowledge from raw videos. As
 HULC [38]                    Video/Lab. Action       65.8          80.9             85.3               shown in Tab. 1 (idx 5) and Tab. 2 (line two), using the basic
 Transformer (Oracle)         Video/Lab. Action       75.4          95.3             96.2
 Transformer                        Video             17.3          24.1             19.2               framework to train on Go videos and robotic videos enables
 VideoWorld                         Video             56.2          75.4             72.1               the model to master the rules of Go, and learn basic robotic
 VideoWorld (+10k data)†            Video             65.3          81.2             79.3               operation skills. On the Go test set, the model demon-
 VideoWorld (+30k data)‡            Video             72.7          91.0             93.8
                                                                                                        strates almost 100% legality, indicating that it has mastered
Table 2. Comparison on CALVIN benchmark. “Lab.” means                                                   rules including prohibitions against repeated moves, suicide
annotated labels. All models have 300M parameters. † and ‡                                              moves, and more advanced rules like ko fights. Addition-
denote using an additional 10k and 30k CALVIN trajectories for
                                                                                                        ally, it achieves nearly a 50% accuracy rate in predicting
training, respectively.
                                                                                                        the best moves, showing a moderate understanding of Go
                                                                                                        strategy. In robotic scenarios, the model also demonstrates a
 Agents
                                       CALVIN                                RLBench                    certain ability to complete tasks. Compared to Go, handling
                           Push    Open/Close      Turn on/off        Microwave       Fridge            more complex appearance without relying on pre-training
 Transformer (Oracle)      61.3       79.5              78.0               72.1        69.0             imposes higher demands on the model’s generation quality.
 Transformer                6.5       13.0              15.6               12.0        10.9
 VideoWorld                56.0       74.8              74.5               67.1        62.5             Representation of visual change is crucial. While the
 Table 3. Results of joint training on CALVIN and RLBench.
                                                                                                        basic framework can learn from video, we find that using
                                                                                                        more compact representations of visual changes yields sig-
                                                                                                        nificantly better performance and efficiency. In Go, a state
                                                                                                        sequence encodes each move and its corresponding posi-
5.2. Benchmarks                                                                                         tional token to represent changes on the board; in contrast,
We evaluate VideoWorld on three benchmarks: Video-                                                      raw video captures additional visual details beyond these
GoBench, CALVIN and RLBench. Go tests long-horizon                                                      key actions, thus requiring a substantially larger number of
reasoning and complex forward planning, while the latter                                                tokens. Although the state-based approach is deficient in
two involve more intricate visual information. For Go, we                                               representing local patterns and shapes among stones—an
use the evaluation metric detailed in Sec. 4.2. In CALVIN                                               important property in Go—its compactness leads to higher
benchmark, our model controls a Franka Emika Panda robot                                                learning efficiency and better results. As shown in Tab. 1,
with a parallel-jaw gripper in an environment with a desk,                                              training with these state sequences significantly improves
openable drawer, colored blocks, and an LED and light                                                   performance across all metrics (idx 4 vs. 5) under the
bulb. We evaluate three tasks: Push Blocks, Open/Close                                                  same data budget. Fig. 2 further demonstrates that the
Drawer, and Turn On/Off Light. Each task is specified by an                                             state representation converges faster. In robotic scenarios,
instruction label, such as “go push the red block                                                       although fully representing the environment with state se-
right”, which is provided to the transformer as a con-                                                  quences may not be feasible, adding action labels for each
dition for video generation. In RLBench benchmark, the                                                  frame still markedly boosts task completion rates. These
model controls the same robotic arm, but the environment                                                findings underscore the importance of a compact represen-
and camera views differ from CALVIN. We evaluate two                                                    tation of visual change for effective video learning.
tasks: Close Microwave and Close Fridge. Object positions
                                                                                                        5.4. Results with LDM
in both environments are randomly generated for each exe-
cution. We sample 500 tasks randomly and record the suc-                                                Based on the above observations, we introduce the Latent
cess rate.                                                                                              Dynamics Model (LDM) to enhance the efficiency and ef-

## Page 8

Compression             Go                   Compression               CALVIN                         Code              Go
     length H      Act-Value Act-Acc.             length H      Push   Open/Close Turn On/Off             Index    Act-Value Act-Acc.
      baseline       47.5      44.3                baseline     12.7      20.8       15.6                 None       73.9      80.9
         1           70.3      77.0                    1        33.7      53.6       67.3                   1        46.2      42.1
         3           72.5      80.6                    5        46.8      66.1       69.6                   2        69.5      76.6
         5           73.9      80.9                   10        50.3      71.1       69.7                   3        72.1      80.6
                                                                                                           All       45.8      43.7
  (a) Different Compression length on Go.        (b) Different Compression length on CALVIN.      (c) Intervene latent codes with different index
       LDM                   Go                         CALVIN                           Data       Data                Go
   codebook size   Act-Value Act-Acc.       Push Open/Close Turn On/Off                 source    amount Act-Value Act-Acc.
        729           65.5         71.1     12.9      20.0          16.0                Human†     6.8M         34.6         34.8
       15,625         69.3         72.8     20.5      24.1          36.3                Human      6.8M         71.5         75.7
       64,000         73.9         80.9     50.3      71.1          69.7                KataGo     3.2M         70.8         77.5
      262,144         50.1         53.2     29.8      30.0          31.7                All         10M         73.9         80.9
                   (d) Different codebook size of LDM.                     (e) Data source ablation. † means human data without re-annotation.

                         Table 4. Ablations and analysis. We conduct all experiments based on our 50M model.

 Prediction            Go                       CALVIN
   Target     Act-Value   Act-Acc.   Push   Open/Close Turn on/off
                                                                         in more visually complex scenarios. Furthermore, we use
   video        47.5       44.3      12.7      20.8       15.6           a supervised learning agent [66] to generate an additional
    code        73.0       78.6      47.2      70.0       65.1           30k trajectory data in the CALVIN environment, which we
 code/video     73.9       80.9      50.3      71.1       69.7
                                                                         incorporate into VideoWorld’s training. As shown in Tab. 2,
  Table 5. Latent code prediction only with 50M parameters.              VideoWorld demonstrates data scaling capabilities, further
                                                                         approaching oracle performance as data volume increases.
                                                                         This demonstrates the potential of our method for applica-
                                                                         tion in larger-scale training.
fectiveness of video learning, resulting VideoWorld model.
                                                                         Generalization across multiple environments. To fur-
Results on Go. In Tab. 1, we compare VideoWorld with                     ther validate VideoWorld’s generalization across different
three official KataGo models calibrated to human skill lev-              environments, we introduce two additional tasks from RL-
els: 1-dan, 5-dan, and 9-dan. The 1-dan model represents                 Bench, which are visually distinct from CALVIN: closing
players with a foundational understanding of Go, while                   microwave and closing fridge. For each task, we generate
the 5-dan and 9-dan levels indicate progressively advanced               10k trajectories and train VideoWorld on these data com-
skills, with 9-dan serving as an Oracle at the highest human             bined with CALVIN. We then evaluate the task success rate
level. Notably, all these models are RL-based, using search              in both environments. As shown in Tab. 3, VideoWorld gen-
and reward mechanisms.                                                   eralizes well across two settings, simultaneously mastering
    We evaluate VideoWorld at three parameter scales: 50M,               skills in two environments and approaching oracle perfor-
150M, and 300M. All models show strong generalization                    mance. Reinforcement learning methods often struggle to
on novel boards. Even the smallest model, VideoWorld-                    generalize across different environments, as they heavily
50M surpasses KataGo-1d (Elo 2093 vs. 2019), while                       rely on task-specific states/action/rewards, etc. This also
VideoWorld-300M outperforms the human-level KataGo-                      demonstrates the potential of our method to serve as a gen-
5d (Elo 2317 vs. 2253), demonstrating VideoWorld’s strong                eral knowledge learner. See Supp. A for more details.
capability for mastering complex tasks. Compared to its
counterpart without LDM, VideoWorld shows a significant                  5.5. Understanding Learned Knowledge with LDM
improvement (Elo 2317 vs. 1998), underscoring the bene-                  The latent representation learned in LDM provides valu-
fits of learning with latent representations.                            able insights into the knowledge learning process of Vide-
    Furthermore, we observe that performance across all                  oWorld. Below we offer an in-depth analysis of what our
metrics improves consistently with model size, suggesting                model learns through latent representations.
that VideoWorld’s knowledge learning capabilities continue               LDM learns patterns in the training set. As shown in
to scale effectively, with potential for further enhancements            Fig. 4, the latent codes on the training set capture both short-
as model size increases.                                                 and long-term dependencies, demonstrating the model’s
Results on CALVIN. Tab. 2 presents the results of the mod-               ability to represent knowledge at different temporal scales.
els on the CALVIN benchmark. VideoWorld, relying solely                  In the Go scenario, salient regions in the latent codes corre-
on observed videos and does not use action labels, achieves              spond to common move patterns, indicating that the model
performance close to that of models supervised with real                 effectively embeds multi-step strategies into a compressed
action labels. This demonstrates that our proposed LDM                   space, hence aiding decision-making and reasoning. Simi-
effectively supports video-based knowledge learning, even                larly, in the robotics scenario, the clustering of latent codes

## Page 9

across steps reveals key dynamic dependencies over various
time ranges, thus benefiting diverse manipulation tasks.
LDM enables forward planning during testing. We ex-
amine the role of codes during inference. The visualization
in Fig. 5 shows that codes from different steps group by
output positions, suggesting that VideoWorld models long-
range changes progressively, similar to human forward-
planning. The visualization also includes imagination of the
opponent’s moves, achieving a high average action-value of
71.2% and action accuracy of 74.3%. This indicates that, at
each step, VideoWorld considers long-term changes in the
game situation within the latent space, enabling it to make
strategic moves with a long-term perspective.
   Similar findings are observed in the robotic scenario. We
visualize the predicted latent codes during inference across
different tasks in Fig. 6. Here, H = 9, meaning the trans-
former generates 9 latent codes per time step, correspond-
ing to 9 prediction steps. As shown, the latent codes for
different prediction steps are grouped by task type, indi-
cating that they capture task-relevant dynamics. Codes for
steps 1–4 show greater overlap, likely because they focus on
fine-grained displacements shared across tasks. In contrast,
steps 5–9 show more distinct separation by task type, high-
lighting the model’s ability to progressively capture long-
range changes specific to each task.
LDM generates causally interrelated codes. To further
investigate the impact of the learned latent codes, we con-
duct an intervention experiment in Tab. 4c. We replace la-       Figure 6. Illustration of robotic manipulation and UMAP pro-
tent codes at different time steps with random tokens and        jection of the predicted latent code during inference. Latent codes
observe the effect on performance. Intervening with the first    are visualized through the LDM decoder. The UMAP projection
code has the greatest effect, likely due to the causal depen-    illustrates the 9 predicted latent codes (i.e. H = 9) across differ-
dencies learned among the codes. This aligns with intuition:     ent tasks, with each point color-coded by task type. Visualizations
altering the first code, which represents the immediate next     with a yellow background show the model’s actual robotic arm
optimal decision, affects all future decisions over a longer     control during inference, while those with a green background rep-
horizon. These results highlight the importance of the order     resent the model’s next-frame predictions during training.
and structure of latent codes for effective reasoning.

5.6. More Ablations                                              LDM’s codebook size on knowledge learning. By adjusting
Horizon length in latent dynamics model. Tab. 4a shows           the FSQ level, we test four different codebook sizes to eval-
the effects of varying compression lengths during LDM            uate how this affects the model’s ability to learn effective
training. We use a default compression length of 5 steps for     policies. In the Go scenario, we find that even a smaller vo-
Go and 10 steps for CALVIN. When we vary the compres-            cabulary yields significant improvements; however, this is
sion length while keeping the codebook size constant, we         not the case for the robotic scenario. This discrepancy likely
observe that with a compression length of 1 step (similar to     arises because the robotic scenario involves more motion
pseudo action labels), both Go and CALVIN improvement            and appearance information, requiring a larger vocabulary
significantly over the baseline. For Go, optimal perfor-         to capture essential details. When the vocabulary size be-
mance is at 5 steps, but further increasing the length causes    comes too large, LDM training struggles to converge, lead-
the LDM training to fail to converge. We attribute this to the   ing to a noticeable performance drop in both scenarios.
exponential growth in possible board position variations,        Data quality. Tab. 4e examines the effect of data quality
which overwhelms the codebook and causes training insta-         on learning. Video-GoBench dataset has two types of data:
bility. In contrast, the simpler dynamic changes in CALVIN       human matches and KataGO self-play matches. These data
environment allow for longer compression lengths.                sources have different distributions, and their policy con-
Latent codebook size. Tab. 4d examines the impact of             tent varies, potentially influencing the learning process. We

## Page 10

find that using the original human data significantly impacts
                                                                        the final performance, as it includes players of varying skill
                                                                        levels, highlighting the importance of data quality.
                                                                        Latent code prediction only. To demonstrate the neces-
                                                                        sity of jointly predicting the latent code {ẑth }H
                                                                                                                          h=1 and next
                                                                        frame x̂t+1 given x1:t , we remove the supervision for the
                                                                        next frame x̂t+1 during training. In this setup, frames are
                                                                        only used as input, and only the latent codes are subject
                                                                        to the CE loss. In this case, we retrain an IDM that only
                                                                        receives latent code inputs. As shown in Tab. 5, for both
                     (a) Capture opponent’s stones
                                                                        Go and robotic scenarios, using codes alone significantly
                                                                        improves performance, and incorporating next-frame pre-
                                                                        diction further enhances it. We hypothesize this is because
                                                                        next-frame prediction enhances the model’s understanding
                                                                        of the environment and helps generate more accurate codes.

                                                                        5.7. Visualizations
                                                                        We provide more visualizations of VideoWorld perform-
                                                                        ing Go and robotic tasks in Fig. 7 and Fig. 8, respectively.
                                                                        The Go visualizations are from matches between our 300M
                                                                        VideoWorld and KataGo-5d. With comparable Elo scores,
    (b) Sacrificing short-term gains to capture more opponent stones.   these matches fairly demonstrate of how the model applies
Figure 7. Visualizations of learned Go Strategies. our model            its learned knowledge. In Fig. 7a, our model captures op-
captures opponent stones using the squeeze tactic and self-sacrifice    ponent stones using the squeeze tactic. In Fig. 7b, Vide-
tactic. New black stones are red, new white stones are blue.            oWorld deliberately sacrifices a single stone, prompting the
                                                                        opponent to capture it, thereby creating an opportunity to
                                                                        capture more of the opponent’s stones. This highlights the
                                                                        model’s ability to prioritize long-term planning over short-
                                                                        term gains. For the robotic scenario, we show the model’s
                                                                        actual control results for the robotic arm, demonstrating its
                                                                        understanding of manipulation tasks and ability to execute
                                                                        them effectively.

                                                                        6. Conclusion
                                                                        In this work, we take an initial step toward exploring knowl-
                                                                        edge learning from raw video data using the next token
                                                                        prediction paradigm. We conduct systematic experiments
                                                                        in custom Video Go and robotic simulation environments.
    Figure 8. Visualizations of performing CALVIN tasks.
                                                                        We present two key findings: i) The model can master the
                                                                        rules of Go and learn fundamental robotic operations, and
                                                                        ii) The representation of visual change is crucial for knowl-
                                                                        edge learning. Based on these findings, we propose a la-
                                                                        tent dynamics model (LDM) to boost the efficiency and ef-
                                                                        fectiveness of knowledge acquisition. Although applying
                                                                        this approach to real-world scenarios still faces challenges
                                                                        such as high-quality video generation and generalization,
                                                                        we believe that video generation models have the potential
                                                                        to serve as general knowledge learners and ultimately func-
                                                                        tion as the artificial brain capable of thinking and acting in
    Figure 9. Visualizations of performing RLBench tasks.               the real world.

## Page 11

References                                                                  Barham, Hyung Won Chung, Charles Sutton, Sebastian
                                                                            Gehrmann, et al. Palm: Scaling language modeling with
 [1] Josh Achiam, Steven Adler, Sandhini Agarwal, Lama Ah-                  pathways. Journal of Machine Learning Research, 24(240):
     mad, Ilge Akkaya, Florencia Leoni Aleman, Diogo Almeida,               1–113, 2023. 1
     Janko Altenschmidt, Sam Altman, Shyamal Anadkat, et al.           [14] Rémi Coulom. Whole-history rating: A bayesian rating sys-
     Gpt-4 technical report. arXiv preprint arXiv:2303.08774,               tem for players of time-varying strength. In Computers and
     2023. 1                                                                Games, 2008. 6
 [2] Rohan Anil, Andrew M Dai, Orhan Firat, Melvin John-               [15] Yilun Du, Mengjiao Yang, Bo Dai, Hanjun Dai, Ofir
     son, Dmitry Lepikhin, Alexandre Passos, Siamak Shakeri,                Nachum, Joshua B. Tenenbaum, Dale Schuurmans, and
     Emanuel Taropa, Paige Bailey, Zhifeng Chen, et al. Palm 2              Pieter Abbeel. Vector quantization. IEEE Assp Magazine,
     technical report. arXiv preprint arXiv:2305.10403, 2023. 1             1(2):4–29, 1984. 2
 [3] Jinze Bai, Shuai Bai, Yunfei Chu, Zeyu Cui, Kai Dang,             [16] Yilun Du, Mengjiao Yang, Bo Dai, Hanjun Dai, Ofir
     Xiaodong Deng, Yang Fan, Wenbin Ge, Yu Han, Fei                        Nachum, Joshua B. Tenenbaum, Dale Schuurmans, and
     Huang, et al. Qwen technical report. arXiv preprint                    Pieter Abbeel. Learning universal policies via text-guided
     arXiv:2309.16609, 2023. 1                                              video generation. In NeurIPS, 2023. 1, 3, 5
 [4] Andreas Blattmann, Tim Dockhorn, Sumith Kulal, Daniel             [17] Eva Eigner and Thorsten Händler. Determinants of llm-
     Mendelevitch, Maciej Kilian, Dominik Lorenz, Yam Levi,                 assisted decision-making. arXiv preprint arXiv:2402.17385,
     Zion English, Vikram Voleti, Adam Letts, et al. Stable video           2024. 1
     diffusion: Scaling latent video diffusion models to large         [18] Xidong Feng, Yicheng Luo, Ziyan Wang, Hongrui Tang,
     datasets. arXiv preprint arXiv:2311.15127, 2023. 3                     Mengyue Yang, Kun Shao, David Mguni, Yali Du, and Jun
 [5] Ronald J Brachman. Knowledge Representation and Rea-                   Wang. Chessgpt: Bridging policy learning and language
     soning. Morgan Kaufman/Elsevier, 2004. 1                               modeling. Advances in Neural Information Processing Sys-
 [6] Tim Brooks, Bill Peebles, Connor Holmes, Will DePue,                   tems, 36, 2024. 3
     Yufei Guo, Li Jing, David Schnurr, Joe Taylor, Troy Luh-          [19] Xin Gu, Guang Chen, Yufei Wang, Libo Zhang, Tiejian
     man, Eric Luhman, Clarence Ng, Ricky Wang, and Aditya                  Luo, and Longyin Wen. Text with knowledge graph aug-
     Ramesh. Video generation models as world simulators.                   mented transformer for video captioning. In Proceedings of
     2024. 3                                                                the IEEE/CVF conference on computer vision and pattern
 [7] Tom Brown, Benjamin Mann, Nick Ryder, Melanie Sub-                     recognition, pages 18941–18951, 2023. 1
     biah, Jared D Kaplan, Prafulla Dhariwal, Arvind Neelakan-         [20] Xin Gu, Heng Fan, Yan Huang, Tiejian Luo, and Libo Zhang.
     tan, Pranav Shyam, Girish Sastry, Amanda Askell, et al. Lan-           Context-guided spatio-temporal video grounding. In Pro-
     guage models are few-shot learners. Advances in neural in-             ceedings of the IEEE/CVF Conference on Computer Vision
     formation processing systems, 33:1877–1901, 2020. 1                    and Pattern Recognition, pages 18330–18339, 2024. 1
 [8] Jake Bruce, Michael D Dennis, Ashley Edwards, Jack                [21] Xun Guo, Mingwu Zheng, Liang Hou, Yuan Gao, Yufan
     Parker-Holder, Yuge Shi, Edward Hughes, Matthew Lai,                   Deng, Pengfei Wan, Di Zhang, Yufan Liu, Weiming Hu,
     Aditi Mavalankar, Richie Steigerwald, Chris Apps, et al. Ge-           Zhengjun Zha, et al. I2v-adapter: A general image-to-video
     nie: Generative interactive environments. In Forty-first Inter-        adapter for diffusion models. In ACM SIGGRAPH 2024
     national Conference on Machine Learning, 2024. 3                       Conference Papers, pages 1–12, 2024. 3
 [9] Richard W Byrne and Anne E Russon. Learning by imi-               [22] Kunyang Han, Yibo Hu, Mengxue Qu, Hailin Shi, Yao Zhao,
     tation: A hierarchical approach. Behavioral and brain sci-             and Yunchao Wei. Rose: Revolutionizing open-set dense
     ences, 21(5):667–684, 1998. 1                                          segmentation with patch-wise perceptual large multimodal
[10] Dingyang Chen, Qi Zhang, and Yinglun Zhu. Efficient se-                model, 2024. 1
     quential decision making with large language models. In           [23] Alex Havrilla, Yuqing Du, Sharath Chandra Raparthy,
     Proceedings of the 2024 Conference on Empirical Methods                Christoforos Nalmpantis, Jane Dwivedi-Yu, Maksym Zhu-
     in Natural Language Processing, pages 9157–9170, Miami,                ravinskyi, Eric Hambro, Sainbayar Sukhbaatar, and Roberta
     Florida, USA, 2024. Association for Computational Linguis-             Raileanu. Teaching large language models to reason with
     tics. 1                                                                reinforcement learning. arXiv preprint arXiv:2403.04642,
[11] Lu Chen, Yuxuan Huang, Yixing Li, Yaohui Jin, Shuai Zhao,              2024. 1
     Zilong Zheng, and Quanshi Zhang. Alignment between the            [24] Jonathan Ho, Ajay Jain, and Pieter Abbeel. Denoising dif-
     decision-making logic of llms and human cognition: A case              fusion probabilistic models. Advances in neural information
     study on legal llms. arXiv preprint arXiv:2410.09083, 2024.            processing systems, 33:6840–6851, 2020. 3
     1                                                                 [25] William Hoppitt and Kevin N Lala. Social learning: an in-
[12] Mark Chen, Alec Radford, Rewon Child, Jeffrey Wu, Hee-                 troduction to mechanisms, methods, and models. In Social
     woo Jun, David Luan, and Ilya Sutskever. Generative pre-               learning. Princeton University Press, 2013. 1
     training from pixels. In Proceedings of the 37th Interna-         [26] Wenlong Huang, Pieter Abbeel, Deepak Pathak, and Igor
     tional Conference on Machine Learning, pages 1691–1703.                Mordatch. Language models as zero-shot planners: Extract-
     PMLR, 2020. 3                                                          ing actionable knowledge for embodied agents. In Interna-
[13] Aakanksha Chowdhery, Sharan Narang, Jacob Devlin,                      tional conference on machine learning, pages 9118–9147.
     Maarten Bosma, Gaurav Mishra, Adam Roberts, Paul                       PMLR, 2022. 1

## Page 12

[27] Wenlong Huang, Pieter Abbeel, Deepak Pathak, and Igor          [43] Long Ouyang, Jeffrey Wu, Xu Jiang, Diogo Almeida, Car-
     Mordatch. Language models as zero-shot planners: Extract-           roll Wainwright, Pamela Mishkin, Chong Zhang, Sandhini
     ing actionable knowledge for embodied agents. In Interna-           Agarwal, Katarina Slama, Alex Ray, et al. Training language
     tional conference on machine learning, pages 9118–9147.             models to follow instructions with human feedback. Ad-
     PMLR, 2022. 3                                                       vances in neural information processing systems, 35:27730–
[28] Stephen James, Zicong Ma, David Rovick Arrojo, and An-              27744, 2022. 3
     drew J. Davison. Rlbench: The robot learning benchmark &       [44] William Peebles and Saining Xie. Scalable diffusion models
     learning environment, 2019. 2                                       with transformers. In Proceedings of the IEEE/CVF Inter-
[29] Albert Q Jiang, Alexandre Sablayrolles, Arthur Mensch,              national Conference on Computer Vision, pages 4195–4205,
     Chris Bamford, Devendra Singh Chaplot, Diego de las                 2023. 3
     Casas, Florian Bressand, Gianna Lengyel, Guillaume Lam-        [45] Mengxue Qu, Yu Wu, Wu Liu, Xiaodan Liang, Jingkuan
     ple, Lucile Saulnier, et al. Mistral 7b. arXiv preprint             Song, Yao Zhao, and Yunchao Wei. Rio: A benchmark for
     arXiv:2310.06825, 2023. 1                                           reasoning intention-oriented objects in open environments,
[30] Siyu Jiao, Hongguang Zhu, Jiannan Huang, Yao Zhao, Yun-             2023. 1
     chao Wei, and Humphrey Shi. Collaborative vision-text rep-     [46] Mengxue Qu, Xiaodong Chen, Wu Liu, Alicia Li, and Yao
     resentation optimizing for open-vocabulary segmentation,            Zhao. Chatvtg: Video temporal grounding via chat with
     2024. 1                                                             video dialogue large language models, 2024.
[31] Diederik P Kingma. Auto-encoding variational bayes. arXiv      [47] Zhongwei Ren, Zhicheng Huang, Yunchao Wei, Yao Zhao,
     preprint arXiv:1312.6114, 2013. 3                                   Dongmei Fu, Jiashi Feng, and Xiaojie Jin. Pixellm: Pixel
[32] Takeshi Kojima, Shixiang Shane Gu, Machel Reid, Yutaka              reasoning with large multimodal model, 2024. 1
     Matsuo, and Yusuke Iwasawa. Large language models are          [48] Anian Ruoss, Grégoire Delétang, Sourabh Medapati, Jordi
     zero-shot reasoners. Advances in neural information pro-            Grau-Moya, Li Kevin Wenliang, Elliot Catt, John Reid, Can-
     cessing systems, 35:22199–22213, 2022. 1                            nada A. Lewis, Joel Veness, and Tim Genewein. Amor-
                                                                         tized planning with large-scale transformers: A case study
[33] Harrison Lee, Samrat Phatale, Hassan Mansoor, Thomas
                                                                         on chess, 2024. 3, 6
     Mesnard, Johan Ferret, Kellie Lu, Colton Bishop, Ethan
     Hall, Victor Carbune, Abhinav Rastogi, et al. Rlaif: Scaling   [49] Stuart J Russell and Peter Norvig. Artificial intelligence: a
     reinforcement learning from human feedback with ai feed-            modern approach. Pearson, 2016. 1
     back. arXiv preprint arXiv:2309.00267, 2023. 3                 [50] Dominik Schmidt and Minqi Jiang. Learning to act without
[34] McInnes Leland, Healy John, and Melville James. Umap:               actions. arXiv preprint arXiv:2312.10812, 2023. 3
     Uniform manifold approximation and projection. The Jour-       [51] Wentao Shi, Xiangnan He, Yang Zhang, Chongming Gao,
     nal of Open Source Software, 2018. 5, 6                             Xinyue Li, Jizhi Zhang, Qifan Wang, and Fuli Feng. Enhanc-
                                                                         ing long-term recommendation with bi-level learnable large
[35] Kenneth Li, Aspen K Hopkins, David Bau, Fernanda Viégas,
                                                                         language model planning. arXiv preprint arXiv:2403.00843,
     Hanspeter Pfister, and Martin Wattenberg. Emergent world
                                                                         2024. 1
     representations: Exploring a sequence model trained on a
     synthetic task. In The Eleventh International Conference on    [52] David Silver, Aja Huang, Chris J Maddison, Arthur Guez,
     Learning Representations, 2023. 3                                   Laurent Sifre, George Van Den Driessche, Julian Schrit-
                                                                         twieser, Ioannis Antonoglou, Veda Panneershelvam, Marc
[36] Ollie Liu, Deqing Fu, Dani Yogatama, and Willie
                                                                         Lanctot, et al. Mastering the game of go with deep neural
     Neiswanger. Dellma: A framework for decision making un-
                                                                         networks and tree search. nature, 529(7587):484–489, 2016.
     der uncertainty with large language models. arXiv preprint
                                                                         2
     arXiv:2402.02392, 2024. 1
                                                                    [53] Chan Hee Song, Jiaman Wu, Clayton Washington, Brian M
[37] Ilya Loshchilov and Frank Hutter. Decoupled weight decay
                                                                         Sadler, Wei-Lun Chao, and Yu Su. Llm-planner: Few-shot
     regularization, 2019. 6
                                                                         grounded planning for embodied agents with large language
[38] Corey Lynch and Pierre Sermanet. Language conditioned               models. In Proceedings of the IEEE/CVF International Con-
     imitation learning over unstructured data, 2021. 7                  ference on Computer Vision, pages 2998–3009, 2023. 1
[39] Oier Mees, Lukas Hermann, and Wolfram Burgard. What            [54] Yang Song, Jascha Sohl-Dickstein, Diederik P Kingma, Ab-
     matters in language conditioned robotic imitation learning          hishek Kumar, Stefano Ermon, and Ben Poole. Score-based
     over unstructured data, 2022. 7                                     generative modeling through stochastic differential equa-
[40] Oier Mees, Lukas Hermann, Erick Rosete-Beas, and Wol-               tions. In International Conference on Learning Represen-
     fram Burgard.       Calvin: A benchmark for language-               tations, 2021. 3
     conditioned policy learning for long-horizon robot manipu-     [55] Gemini Team, Rohan Anil, Sebastian Borgeaud, Jean-
     lation tasks. IEEE Robotics and Automation Letters (RA-L),          Baptiste Alayrac, Jiahui Yu, Radu Soricut, Johan Schalkwyk,
     7(3):7327–7334, 2022. 2                                             Andrew M Dai, Anja Hauth, Katie Millican, et al. Gemini: a
[41] Fabian Mentzer, David Minnen, Eirikur Agustsson, and                family of highly capable multimodal models. arXiv preprint
     Michael Tschannen. Finite scalar quantization: Vq-vae made          arXiv:2312.11805, 2023. 1
     simple. In ICLR, 2024. 4, 5                                    [56] Hugo Touvron, Thibaut Lavril, Gautier Izacard, Xavier
[42] OGS. Online-go. 2024. 6                                             Martinet, Marie-Anne Lachaux, Timothée Lacroix, Baptiste

## Page 13

Rozière, Naman Goyal, Eric Hambro, Faisal Azhar, Aure-               thoughts: Deliberate problem solving with large language
     lien Rodriguez, Armand Joulin, Edouard Grave, and Guil-               models. Advances in Neural Information Processing Sys-
     laume Lample. Llama: Open and efficient foundation lan-               tems, 36, 2024. 3
     guage models, 2023. 1, 4                                         [71] Seonghyeon Ye, Joel Jang, Byeongguk Jeon, Sejune Joo,
[57] Aaron van den Oord, Oriol Vinyals, and Koray                          Jianwei Yang, Baolin Peng, Ajay Mandlekar, Reuben Tan,
     Kavukcuoglu.       Neural discrete representation learning.           Yu-Wei Chao, Bill Yuchen Lin, et al. Latent action pretrain-
     In NeurIPS, 2017. 2                                                   ing from videos. arXiv preprint arXiv:2410.11758, 2024. 3
[58] Aaron Van Den Oord, Oriol Vinyals, et al. Neural discrete        [72] Lijun Yu, Yong Cheng, Kihyuk Sohn, José Lezama, Han
     representation learning. Advances in neural information pro-          Zhang, Huiwen Chang, Alexander G Hauptmann, Ming-
     cessing systems, 30, 2017. 3                                          Hsuan Yang, Yuan Hao, Irfan Essa, et al.              Magvit:
[59] A Vaswani. Attention is all you need. Advances in Neural              Masked generative video transformer. In Proceedings of
     Information Processing Systems, 2017. 3                               the IEEE/CVF Conference on Computer Vision and Pattern
[60] Jiacong Wang, Bohong Wu, Haiyong Jiang, Zhou Xun, Xin                 Recognition, pages 10459–10469, 2023. 3
     Xiao, Haoyuan Guo, and Jun Xiao. World to code: Multi-           [73] Lijun Yu, José Lezama, Nitesh B. Gundavarapu, Luca Ver-
     modal data generation via self-instructed compositional cap-          sari, Kihyuk Sohn, David Minnen, Yong Cheng, Vigh-
     tioning and filtering. In Proceedings of the 2024 Confer-             nesh Birodkar, Agrim Gupta, Xiuye Gu, Alexander G.
     ence on Empirical Methods in Natural Language Processing,             Hauptmann, Boqing Gong, Ming-Hsuan Yang, Irfan Essa,
     pages 4608–4623, 2024. 1                                              David A. Ross, and Lu Jiang. Language model beats diffu-
[61] Xinlong Wang, Wen Wang, Yue Cao, Chunhua Shen, and                    sion – tokenizer is key to visual generation, 2024. 4
     Tiejun Huang. Images speak in images: A generalist               [74] Lifan Yuan, Ganqu Cui, Hanbin Wang, Ning Ding, Xingyao
     painter for in-context visual learning. In Proceedings of             Wang, xJia Deng, Boji Shan, Huimin Chen, Ruobing Xie,
     the IEEE/CVF Conference on Computer Vision and Pattern                Yankai Lin, et al. Advancing llm reasoning generalists with
     Recognition, pages 6830–6839, 2023. 3                                 preference trees. arXiv preprint arXiv:2404.02078, 2024. 1
[62] Zihao Wang, Shaofei Cai, Guanzhou Chen, Anji Liu, Xi-            [75] Yabo Zhang, Yuxiang Wei, Dongsheng Jiang, Xiaopeng
     aojian Ma, Yitao Liang, and Team CraftJarvis. Describe,               Zhang, Wangmeng Zuo, and Qi Tian.               Controlvideo:
     explain, plan and select: interactive planning with large lan-        Training-free controllable text-to-video generation. arXiv
     guage models enables open-world multi-task agents. In Pro-            preprint arXiv:2305.13077, 2023. 3
     ceedings of the 37th International Conference on Neural In-
     formation Processing Systems, pages 34153–34189, 2023. 1
[63] Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten
     Bosma, Fei Xia, Ed Chi, Quoc V Le, Denny Zhou, et al.
     Chain-of-thought prompting elicits reasoning in large lan-
     guage models. Advances in neural information processing
     systems, 35:24824–24837, 2022. 1, 3
[64] Andrew Whiten, Victoria Horner, and Frans BM De Waal.
     Conformity to cultural norms of tool use in chimpanzees.
     Nature, 437(7059):737–740, 2005. 1
[65] David J Wu. Accelerating self-play learning in go. arXiv
     preprint arXiv:1902.10565, 2019. 2, 6
[66] Hongtao Wu, Ya Jing, Chilam Cheang, Guangzeng Chen,
     Jiafeng Xu, Xinghang Li, Minghuan Liu, Hang Li, and Tao
     Kong. Unleashing large-scale video generative pre-training
     for visual robot manipulation, 2023. 8
[67] An Yang, Baosong Yang, Binyuan Hui, Bo Zheng, Bowen
     Yu, Chang Zhou, Chengpeng Li, Chengyuan Li, Dayiheng
     Liu, Fei Huang, et al. Qwen2 technical report. arXiv preprint
     arXiv:2407.10671, 2024. 1
[68] Sherry Yang, Jacob Walker, Jack Parker-Holder, Yilun Du,
     Jake Bruce, Andre Barreto, Pieter Abbeel, and Dale Schu-
     urmans. Video as the new language for real-world decision
     making. arXiv preprint arXiv:2402.17139, 2024. 3
[69] Zhuoyi Yang, Jiayan Teng, Wendi Zheng, Ming Ding, Shiyu
     Huang, Jiazheng Xu, Yuanming Yang, Wenyi Hong, Xiao-
     han Zhang, Guanyu Feng, et al. Cogvideox: Text-to-video
     diffusion models with an expert transformer. arXiv preprint
     arXiv:2408.06072, 2024. 3
[70] Shunyu Yao, Dian Yu, Jeffrey Zhao, Izhak Shafran, Tom
     Griffiths, Yuan Cao, and Karthik Narasimhan. Tree of

## Page 14

VideoWorld: Exploring Knowledge Learning from Unlabeled Videos
                                              Supplementary Material
A. Implementation Details                                         Config                       LDM                      AR Transformer
                                                                  optimizer                    AdamW                    AdamW
                                                                  base learning rate           5.4e-5                   3.0e-5
Training details. We present the detailed training configu-
                                                                  weight decay                 0.01                     0
rations of latent dynamics model and auto-regressive trans-       optimizer monmentum          β1 , β2 =0.5,0.9         β1 , β2 =0.9,0.98
former in Tab. A.1.                                               batch size                   16                       256(Go),32(CALVIN)
Latent dynamics model. The decoder can be divided into            learning rate schedule       WarmipDecayLR            WarmipDecayLR
                                                                  warmup iterations            3e+4                     3e+4
three parts based on three functions: i) using an encoder         max iterations               1e+5                     1e+6
to causally extract image features; ii) using learnable em-       augmentations                None                     None
beddings to extract change information from the extracted         Training Loss                L2 loss                  Cross Entropy loss
                                                                  Training Target              Reconstruction           Next token pred.
features; iii) using a decoder to causally reconstruct video
frames based on image feature of the initial frame and the
                                                                 Table A.1. Training configurations for the latent dynamics model
learned embeddings. We present the PyTorch-style pseu-           (LDM) and auto-regressive (AR) transformer.
docodes for the overall LDM and each part in Alg. 1.
Robotics action execution. Our model generates a set of
latent codes {ẑth }Hh=1 and next frame prediction x̂t+1 based
on language instruction and input sequence x1:t . We feed
{ẑth }H
       h=1 , x̂t+1 and xt into the Inverse Dynamics Model to
obtain corresponding action. The inferred action is executed
in an open-loop manner: after predicting each action, we in-
put it into the environment engine to obtain a new observa-
tion xt+1 , which is then appended to the input sequence for
the next prediction cycle. In Fig. 6, we visualize the model’s
next-frame predictions and the actual control results of the
robotic arm. We find that the model’s next-frame predic-
                                                                            (a) Distribution of board state count in training set
tions align with the task’s execution intent and effectively
control the robotic arm to complete the tasks. We visualize
the latent codes at different time steps during testing and
analyze them in Sec. 5.5.
Inverse dynamics model. The training objective of IDM
is to predict the control signals for the robotic arm, repre-
sented as a 7-dimensional vector that includes the arm’s dis-
placement along the XYZ axes, Euler angles, and the grip-
per’s open/close state. Specifically, IDM uses a ResNet-18
to process the predicted frame, applying a global average
                                                                                 (b) Repetition rate during online battle.
pooling layer to the penultimate feature map to obtain a fea-
ture vector of size (1, 512). Simultaneously, a shared MLP             Figure A.1. Dataset statistics. Best viewed digitally.
transforms the feature vectors of each latent code into a size
of (H, 512), where H, as defined in Sec. 3.2, represents
the number of learnable embeddings or prediction steps in
LDM. Then, the features from the latent codes and the gen-       CALVIN and RLBench. For CALVIN, we maintain the
erated frames are concatenated into a vector of size (H + 1,     original task settings. For RLBench, we generate 20k tra-
512), which is then passed through another MLP with di-          jectory data using a script. RLBench uses the same robotic
mensions (512, 7) followed by a global average pooling           arm and action space as CALVIN, but the environment ap-
layer to produce the final 7 control signals. IDM is trained     pearance and task settings differ significantly. We use the
using AdamW with a learning rate of 1e-4 for a total of 1        combined RLBench and CALVIN datasets to train both the
million steps, with mean squared error as the objective.         LDM and Transformer, while IDM is trained separately in
RLBench evaluation. In Sec. 5.4, we test VideoWorld’s            each environment. Fig. 9 shows VideoWorld performing
ability to perform tasks in two different environments:          robotic tasks in RLBench environment.

## Page 15

Algorithm 1: Pseudo codes of LDM.                          extensive references for the model to learn from. Moreover,
   # Inputs: video:The first frame and its subsequent       due to the combinatorial explosion effect, the proportion of
     H frames [1+H, h, w, 3];                               repeated board states—those encountered during inference
   # Variables: ldm q: Learnable embeddings for H
     time spans [H,C]; image pe:position embedding of       that also appear in the training set—decreases sharply as
     image features;                                        the game progresses when our model competes against re-
   # Functions: CrossAttention();MLP(); up scale();
     down scale(); FSQ(); Causal3DCNN()                     inforcement learning agents. This ensures that good perfor-
 1 def encoder(video):                                      mance cannot rely on memorizing training scenarios, high-
       # video:video sequences.[1+H,h,w,3]
       # The encoder consists of a set of encoder           lighting the model’s generalization ability.
         layers, composed of Causal3DCNN and                Board state count. The Video-GoBench training set con-
         down scale layers.
 2     f = Causal3DCNN(video);# f:[1+H,h,w,C]               tains approximately 400M unique board states. We analyze
 3     for layer in encoder layers:                         their distribution based on move numbers, i.e., the num-
           # process and downsample features using
             Causal3DCNN and down scale.                    ber of stones each state contains. As shown in Fig. A.1a,
 4         f = layer(f)                                     the data features a diverse range of board states, primarily
      # Capture dynamic changes in video.                   concentrated within the first 100 moves, with significantly
 5    z = ldm qformer(f)
 6    return z, f[:0];# f:[1+H,h’,w’,C]. z:[H,C]            fewer states beyond that.
 7 def ldm qformer(f):                                      Board state repetition rate. We collect 400 game records
       # f:features of each frame.[1+H, h’, w’, C]          between our model and KataGo-9d, calculating the over-
 8     q list = []
 9     for h in range(H):                                   lap rate of board states with the training set across differ-
10         query = ldm q[h];# query:[1,C]                   ent move numbers. As shown in Fig. A.1b, the repetition
11         f h = f[:(1+h)];# f h:[1,h’,w’,C]
12         key = f h + image pe;# key:[1,h’,w’,C]           rate drops sharply as the games progress. By move 30, it
13         q h = CrossAttention(q=query, k=key,             reaches zero, with all games continuing beyond this point.
             v=f h);# q h:[1,C]
14         q h = MLP(q h);# q h:[1,C]                       This eliminates the possibility of relying on memory alone
15         q list.append(q h)                               to achieve high performance.
16    q list = stack(q list);# q list:[H,C]
17    return q list
18 def decoder(z, first f):
       # z:ldm query embeddings that captures change
         information in video frames.[H, C];
         first f:image features of first frame.[1, h’,
         w’, C]
       # The decoder consists of a set of decoder
         layers, composed of Causal3DCNN and up scale
         layers.
19     z = repeat interleave(z, h’, dim=-2)
20     z = repeat interleave(z, w’, dim=-1)
21     rec video = cat(first f, z); # [1+H, h’, w’, C]
22     for layer in decoder layers:
           # process and upsample features using
             Causal3DCNN and up scale.
23         rec video = layer(rec video)
24    rec video = Causal3DCNN(rec video)
25    return rec video;# rec video:[1+H, h, w, C]
   # Main Function
26 def latent dynamics model(video):
       # video:video sequences
       # extract change information from video frames
27     z, first f = encoder(video)
28     z = FSQ(z); # quantize z using FSQ
       # LDM training stage
29     if is train:
           # obtain reconstructed video frames.
30         rec video = decoder(z, first f)
           # we train ldm using mse loss.
31          loss = MSE(rec video, video)
32         return loss
33    return z




B. Details on Video-GoBench
In this section, we systematically analyze Video-GoBench.
The benchmark includes many unique board states, offering
