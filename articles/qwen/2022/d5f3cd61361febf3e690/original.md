# OFASys: A Multi-Modal Multi-Task Learning System for Building Generalist Models

Source: https://arxiv.org/pdf/2212.04408

## Page 1

OFAS Y S : A Multi-Modal Multi-Task Learning
                                                    System for Building Generalist Models


                                                   Jinze Bai∗, Rui Men∗, Hao Yang∗, Xuancheng Ren∗, Kai Dang, Yichang Zhang,
                                                 Xiaohuan Zhou, Peng Wang, Sinan Tan, An Yang, Zeyu Cui, Yu Han, Shuai Bai,
                                                       Wenbin Ge, Jianxin Ma, Junyang Lin, Jingren Zhou, Chang Zhou†




arXiv:2212.04408v1 [cs.CV] 8 Dec 2022
                                                                           Damo Academy, Alibaba Inc.
                                                {jinze.bjz, menrui.mr, yh351016, renxuancheng.rxc, dangkai.dk,
                                             yichang.zyc, shiyi.zxh, zheluo.wp, tansinan.tsn, ya235025, zeyu.czy,
                                                 hanyu.han, baishuai.bs, gewenbin.gwb, jason.mjx, junyang.ljy,
                                                          jingren.zhou, ericzhou.zc}@alibaba-inc.com



                                                                                        Abstract

                                                    Generalist models, which are capable of performing diverse multi-modal tasks in
                                                    a task-agnostic way within a single model, have been explored recently. Being,
                                                    hopefully, an alternative to approaching general-purpose AI, existing generalist
                                                    models are still at an early stage, where modality and task coverage is limited.
                                                    To empower multi-modal task-scaling and speed up this line of research, we
                                                    release a generalist model learning system, OFAS Y S , built on top of a declarative
                                                    task interface named multi-modal instruction. At the core of OFAS Y S is the
                                                    idea of decoupling multi-modal task representations from the underlying model
                                                    implementations. In OFAS Y S , a task involving multiple modalities can be defined
                                                    declaratively even with just a single line of code. The system automatically
                                                    generates task plans from such instructions for training and inference. It also
                                                    facilitates multi-task training for diverse multi-modal workloads. As a starting
                                                    point, we provide presets of 7 different modalities and 23 highly-diverse example
                                                    tasks in OFAS Y S , with which we also develop a first-in-kind, single model, OFA+,
                                                    that can handle text, image, speech, video, and motion data. The single OFA+
                                                    model achieves 95% performance in average with only 16% parameters of 15
                                                    task-finetuned models, showcasing the performance reliability of multi-modal
                                                    task-scaling provided by OFAS Y S .
                                                               Available at https://github.com/OFA-Sys/OFASys.


                                        1     Introduction
                                        Deep learning researches have achieved great success in designing curated model structures, data
                                        representations, and training objectives to pursue ultimate performance for a single model on a
                                        narrow field of tasks [91]. Recently, generalist models, e.g., OFA [96], Flamingo [3], GATO [81] and
                                        Unified-IO [61], have been working towards a different vision of performing diverse multi-modal
                                        tasks in a task-agnostic way within a single model.
                                        Inspired by the success of large language models [13, 21, 78], a generalist model expresses any
                                        task intention via natural language and provides unified representations for the same modality data
                                        across all tasks. Such general task representation and task-agnostic learning, which is considered the
                                        prerequisites to approaching general-purpose AI [64], have inspired the potential of generalizing to
                                            ∗ Equal contribution
                                            † Corresponding Author




                                        Preprint. Work in progress.

## Page 2

Model                      Paradigm          Supervised     Multi-Task     Multi-Modal
        GPT [13, 76, 77]             CLM                  7              7               7
        PaLM [21]                    CLM                  7              7               7
        FLAN [103]                   CLM                  3              3               7
        Flamingo [3]                 CLM                  7              3               3(3)
        Gato [81]                    CLM                  3              3               3(4)
        T0 [87]                      S2S                  3              3               7
        OFA [96]                     S2S                  3              3               3(3)
        Unified-IO [61]              S2S                  3              3               3(4)
        OFAS Y S             CLM, S2S, DDPM               3              3               3(7)

Table 1: Approaches to building generalist models. OFAS Y S covers all of the approaches. CLM
stands for causal language modeling, S2S stands for sequence-to-sequence learning, and DDPM
stands for denoising diffusion probabilistic modeling. The numbers in parentheses are the numbers
of supported modalities. The unique modalities supported by OFAS Y S are AUDIO and MOTION.


unseen tasks even with different modality compositions. Despite the disadvantage that no task-specific
model structures are introduced in the finetuning stage, these generalist models have demonstrated
unprecedentedly the possibilities of achieving superior finetuning performance, by task-agnostic
multi-modal and multi-task pretraining.
However, being at an early stage, the research on generalist models is much more complicated in
engineering compared to that on task-specific models, since it requires systematic management of
the relationships among multiple modalities and tasks, in addition to the neural architectures and the
single task optimization. This engineering complexity becomes intractable as the modality and task
population grow to larger scale. While both open-source tensor libraries, such as TensorFlow [1]
and PyTorch [71], and domain-specific libraries, such as Transformers [106] and MMDetection [17],
greatly expedite the development of task-specific models and applications, there is currently no
designated system that provides neat abstractions and tools for task-agnostic generalist model learning.
The inherent diversity and heterogeneity of multi-modal multi-task learning stands out as a major
obstacle in establishing such a system. In conventional practice, different tasks may require a different
model structure and a different training pipeline, all contributing to the state-of-the-arts performance
per task. Although the particular traits of the specific task can be efficiently addressed, it proves hard
to scale, as each new task would demand a new system design.
Recently, studies have shed light on that issue and provided an alternative, scalable way to multi-modal
multi-task learning, drawing inspirations from (a) the task generalization capabilities demonstrated by
pretrained language models [13, 87] and (b) the success of the Transformer architecture in universal
multi-modal learning [19, 75, 96, 97]. This motivates us to decouple the task representation from its
model implementation, which enables researchers to investigate multi-modal task scaling and the
underlying model compositions independently.
In light of this, we propose OFAS Y S , a system designed for building generalist models via multi-
modal multi-task learning. The goal of OFAS Y S is to facilitate the research of multi-modal multi-task
learning with a concise, flexible user interface and a modularized, reusable system design.
For users, OFAS Y S enables both fast prototyping and in-depth customization via a declarative
interface called “Multi-Modal Instruction”. The instruction describes a task using natural language
with multi-modal data placeholders called “slots”. Users can declare a new task in just a single line of
code, or customize task-specific processing and new modalities, which is seamlessly combined with
the instruction interface. As a starting point, OFAS Y S comes with 7 modality presets, i.e., TEXT,
IMAGE, AUDIO, VIDEO, STRUCT, and MOTION, which compose 23 example tasks that vary widely
in modality compositions and task objectives. A brief demonstration of the available modalities and
representative example tasks is shown in Fig. 1.
To realize the goal of OFAS Y S , the system design, which disentangles the complexity of implementing
task-specific pipelines, forms reusable component hierarchies in different granularity: (a) for different
tasks, the model and the training/inference components can form training/inference pipelines, (b) for a
single task, the universal model and the modality-specific model components can form a multi-modal


                                                    2

## Page 3

Instruction (IMAGE & TEXT)                                Instruction (IMAGE, TEXT
Instruction (TEXT Only)
                                                                                           & BOX)
what is the summary              what is the complete image?
,→ of article "[                 ,→ caption: "[TEXT:text]"? -> [                           [IMAGE:img] which
,→ TEXT:src]"? -> [              ,→ IMAGE,preprocess=image_vqgan,                          ,→ region does the
,→ TEXT:tgt]                     ,→ adaptor=image_vqgan]                                   ,→ text "[TEXT:cap]"
                                                                                           ,→ describe? -> [
                                 Data                                                      ,→ BOX:box]
Data
poland ’s main opposition        a city with tall buildings and a large green park.
                                 Result                                                    Data & Result
party tuesday endorsed pres-                                                               cap: taxi
ident lech walesa in an up-
coming presidential run-off
election after a reformed
communist won the first
round of voting .
Result
polish opposition endorses
walesa in presidential run-off
  (a) Text Summarization                      (b) Image Generation                               (c) Image Grounding


   Instruction (VIDEO & TEXT)                                 Instruction (STRUCT & TEXT)
   [VIDEO:video] what does the video                          structured knowledge: "[
   ,→ describe? -> [TEXT:cap]                                 ,→ STRUCT:database]". how to describe
                                                              ,→ the tripleset ? -> [TEXT:tgt]
   Data (Illustration)
                                                              Data
                                                                     Subject   Attribute           Value
                                                                     Cocum     eatType             restaurant
                                                                     Cocum     food                English
                                                                     Cocum     priceRange          moderate
                                                                     Cocum     customer rating     1 out of 5
                                                                     Cocum     familyFriendly      no
                                                              Result
                                                              Cocum is an English restaurant with a moderate
   Result                                                     price range and a customer rating of 1 out of 5. it
   a baseball player hits the ball                            is not family friendly.
                  (d) Video Captioning                                           (e) Table-to-Text


   Instruction (AUDIO & TEXT)                                 Instruction (MOTION & TEXT)
   [AUDIO:wav] what is the text                               motion capture: [TEXT:text] -> [
   ,→ corresponding to the voice? -> [                        ,→ MOTION:bvh_frames]
   ,→ TEXT:text,preprocess=text_phone]
                                                              Data
   Data (Illustration)                                        run and stop
                                                              Result (Illustration)




   Result
   nor is mister klohs manner less interesting than his
   manner
           (f) Automatic Speech Recognition                               (g) Text-to-Motion Synthesis
Figure 1: OFAS Y S enables extremely diverse compositions of modalities for tasks via the instruction
interface. Results are generated by models trained by OFAS Y S .




                                                          3

## Page 4

model computing pipeline, and (c) for a slot in a task, the pre-/post-processors and the adapters can
form modality-specific data pipelines. In addition, the multi-task engine provides support to efficient
multi-task training.
OFAS Y S enables us to train a series of specialist and generalist models, which we name OFA+.
The OFA+ (Specialist) models showcase the capability of the instruction interface, with which one
can expediently compose new tasks. The OFA+ (Generalist) model spans over 7 modalities and
is trained on 17 tasks, suggesting that training a single model with more modalities and tasks is
achievable. Moreover, the OFA+ (Generalist MoE) models with a sparsely-activated universal model
demonstrates promising results. By using a simple multi-task schedule, OFA+ (Generalist MoE)
achieves 95 % of the performance with just 16 % of the parameters of task-finetuned models.
The contribution of OFAS Y S is summarized as follows:

       • OFAS Y S is an open-source generalist model learning system that is designed for multi-
         modal task-scaling. OFAS Y S offers to the community 7 pre-defined modalities and 23
         example tasks for reuse in multi-modal multi-task learning research.
       • OFAS Y S provides an easy-to-use declarative interface that decouples task definitions from
         task implementations, thus enabling fast prototyping. The design of OFAS Y S disentangles
         the complexity of single task pipelines into a hierarchy of components, which can be easily
         reused, customized, and replaced for in-depth research.
       • OFAS Y S trains the first-in-kind models named OFA+ that can understand and generate text,
         image, speech, video, and motion data. The checkpoints are publicly available upon request.

2   Usage with Declarative Multi-Modal Instruction
In the following, we briefly show the basic high-level usage of OFAS Y S about how to represent, train,
and conduct inference on multi-modal tasks with the multi-modal instruction interface. For more
usage illustrations, please refer to Appendices A.1 to A.3.
A multi-modal instruction is a descriptive line of code that specifies what the task is supposed to do
and what kinds of modality of data are involved.

instruction = "[IMAGE:img] what does the image describe? -> [TEXT:cap]"


With the help of instructions, we can create multi-modal tasks as follows, for which OFAS Y S
determines the model structure and training/inference–related components automatically according
to the preset choices or the given customized implementations:

from ofasys import Task, GeneralistModel, Trainer
task1 = Task(instruction1)
task2 = Task(instruction2)


The preceding tasks can then be bound to some dataset and join the training of a generalist model as

task1 = task1.add_dataset(dataset1)
task2 = task2.add_dataset(dataset2)
model = GeneralistModel()
Trainer().fit(model=model, tasks=[task1, task2])


The “GeneralistModel” has various kinds of implementations, which are discussed in Sec. 4.
Such an instruction interface also enables zero-shot inference with generalist model checkpoints,
which allows one to evaluate its generalization ability on unseen tasks:

instruction = '[IMAGE:img] what does the image describe? -> [TEXT:cap]'
data = {'img': 'image_1.jpg'}
output = GeneralistModel.from_pretrained('multitask.pt')\
         .inference(instruction, data=data)



                                                  4

## Page 5

The term “declarative” indicates that a task is created by its formulation rather than the control flow.
Researchers can fix the provided model set while only study task-scaling problems, or fix the task set
to study the underlying model structure. Different from task-specific libraries [17, 106], OFAS Y S
emphasizes on using the same universal model to handle both pretraining and finetuning tasks.

3     User Interface
Now we introduce the details of the instruction user interface, including its formulation and several
instruction examples that illustrate the purpose of each consideration.

3.1    Core Concepts

To allow tasks of diverse forms and multi-modal data of diverse organizations, OFAS Y S supports the
following formulation of instructions (expressed in regular expressions):
   instruction:            sentence->sentence
      sentence:            (plain_text|meta_slot)+
     meta_slot:            slot|expanded_pattern
          slot:            \[type(:name)?(,attribute)*\]
     attribute:            (key(=value)?)*
name,key,value:            [_A-Za-z0-9]+


An instruction consists of two “sentences” connected by an arrow “->”.3 A sentence contains
multiple segments, each of which is either “plain texts” describing the task goals or a “meta_slot”
describing the multi-modal data. A “meta_slot” can be either a “slot” or an “expanded_pattern”
consisting of slots.
A slot, identified by square brackets from plain text segments, is the basic processing unit of OFAS Y S .
A slot consists of a “type”, a “name”, and optional “attributes” of “key=value” pairs. OFAS Y S uses
these metadata to configure the modality-aware data processing. The type specifies the modality
of the data. The name is used to retrieve data from the data source. The attributes customize data
processing.
The expanded pattern allows the system to register more syntax on the instruction. There are
some typical patterns in OFAS Y S working in progress, e.g., the “interleaved_pattern” and the
“contrastive_pattern”.
   expanded_pattern:               interleaved_pattern|contrastive_pattern
interleaved_pattern:               \[slot+\]\*
contrastive_pattern:               \[slot\|slot\]


The interleaved_pattern is signaled by brackets and a following asterisk and can contain multiple
inner slots. It provides theoretical support to aligned multi-modal data of variable lengths. The actual
number of inner slots in the computation is determined by the data rather than the instruction. The
contrastive_pattern provides syntax support for contrastive learning.

3.2    Instruction Examples

In the following, we demonstrate several representative tasks written by instructions, to help under-
stand how these concepts work in practice.

Slot Type and Name. A slot is only attached with one unique modality, whose type is represented
as the slot type. The slot name is used mainly for field mapping in dataset.
    Illustration 1. Basic Image Captioning
    [IMAGE:img] what does the image describe? -> [TEXT:cap]


    The two sentences separated by “->” describe the task input and its desired output, respectively.
    In this case, “[IMAGE:img]” specifies that there is an image input bound to a data column

    3 The arrow is neither the input nor the output to the system. It is for the system to identify encoder slots from decoder slots.




                                                                 5

## Page 6

named img in the dataset. The plain texts in the instruction indicate the task is about captioning
    an image. The output of the task is a text sequence, which is the cap column in the dataset.

Attributes. Attributes allow fine-grained control over a certain slot. Users can exploit built-in
attributes or implement customized ones.
    Illustration 2. MNLI with Prompt Prefix
    can text1 [TEXT:s1] imply text2 [TEXT:s2]? -> can text1 [TEXT:s1,no_loss]
    ,→ imply text2 [TEXT:s2,no_loss] ? [TEXT:label,closed_set]


    For text classification tasks, e.g., MNLI [105], we find it helpful to repeat the source as prompt
    prefix in the output [96]. However, the decoder slots default to the cross-entropy loss, which
    can be disabled using shortcut no_loss. The prefixes are also ensured to be generated by
    OFAS Y S in inference. MNLI also has a limited label space, which can be constrained using the
    attribute closed_set. Enumeration of the closed set is specified in the task configuration.

Variable-Length Slots. It is not uncommon for a task to generate several outputs of the same type,
e.g., object detection in computer vision. OFAS Y S can support such type of tasks with variable-length
slots using the interleaved_pattern.
    Illustration 3. Object Detection with variable-length slots.
    [IMAGE:img] detect the objects in the image. -> [[BOX][TEXT]]*


    The output in object detection is normally a bounding box with its label. However, an image
    may contain several objects, whose number is not known in advance.

Custom Slot. One can define their own type of slots to do interesting stuff. The example in Illus. 4
showcases the versatility of the slot concept. For guidance on how to support a new type of slot,
please refer to Appendix A.3.
    Illustration 4. Image Captioning with Prompt-Tuning.
    [IMAGE:img] [PROMPT:pt,len=100,prefix-tuning] -> [TEXT:cap]


    The instruction specifies a job with the customly-defined “PROMPT” slot type. OFAS Y S
    registers “len=100” learnable embeddings to each layer using the name “pt”, appends them to
    the source sequence for each example, and trains them using “prefix-tuning” [56]

The preceding examples demonstrate the generality and versatility of the proposed user interface,
which enables expedient task prototyping. Overall, the instruction formulation (together with
appropriate implementation) allows the expression of diverse task paradigms. In theory, it can not
only describe tasks of CLM, S2S, and DDPM paradigms shown in Tab. 1, but also support paradigms
such as soft prompt tuning in NLP [56] through custom slots, CLIP-style contrastive learning [75]
through custom criteria, and Flamingo-style in-context learning [3] with custom instruction parsing.

4     System Design and Implementation
In this section, we start from the motivation of the system design with its relation to the instruction
interface, and further introduce the details of the system implementation to reveal the considerations
in realizing the design.

4.1    Scaling Challenges in Training Multi-Modal Multi-Task Models

Frameworks such as fairseq [67] and transformers [106], have de facto standardized and streamlined
the procedures of a specialized group of deep learning methods, reducing the development cost of
handling task-specific training and inference. However, these frameworks are not sufficient with
the surge of multi-modal and multi-task learning [4, 61, 82, 87, 96, 99, 102], which faces profound
challenges in terms of the heterogeneity of multi-modal data, the diversity of task formulation,


                                                    6

## Page 7

Multi-Task Engine
                       Logical Scheduler                             Physical Scheduler                               Profiler & Monitor



                                                                     Single Task Plan

                  Inference                                               Model                                                  Training
                 Components                                             Components                                             Components

                   Generator                              Output Data Adapter & Postprocessor                                     Criterion

                 Auto-Regressive                 Image       Audio       Text       Video      Motion       BOX                 Cross-Entropy
                 Token Generator                                                                                                  Criterion


                                                                       Universal Model
                 Auto-Regressive                                                                                                 Speech CTC
                 Feature Generator                                                                                                Criterion
                                                  Encoder-Decoder         Decoder-Only         Sparsely-Activated


                    Diffusion                                                                                                      Diffusion
                    Generator                                                                                                      Criterion
                                                           Input Data Preprocessor & Adapter

                       …                         Image       Audio       Text       Video      Motion       BOX                         …



                                                             Declarative User Interface
                        Task 1 =     [IMAGE]         Which region does the text             [TEXT]       describe ?    ->      [BOX]

                        Task 2 =     [AUDIO]               The audio says                                              ->      [TEXT]


                        Task 3 =           Let’s move according to the text :               [TEXT]                     ->     [MOTION]




Figure 2: Overview of main components and their organization in OFAS Y S . The declarative user
interface is realized with a hierarchy of reusable components. Based on instructions, OFAS Y S
automatically generates plans for single task execution in both training and inference. Moreover, the
multi-task engine provides support to efficient multi-task learning.


and the complexity of scalable schedule of computation. Researchers have to, on their own, (a)
implement specific data processing procedures for every task, (b) adapt the model structure and
computation to each task with different feature extractors and losses, (c) manually determine the task
precedence during optimization for the model performance, and (d) manage sample batching, op-level
replacement of highly diverse task workloads in distributed environment, for training efficiency.
To facilitate multi-modal multi-task learning towards generalist models, we develop the One-For-All
System (OFASys) to seamlessly integrate multiple modalities and multiple tasks into a single frame-
work with universal models, as well as automatic task schedulers to manage multi-task execution.

4.2   System Overview

We illustrate the overview of the system with an example of the data flow of a single task to show
how heterogeneous inputs are processed by OFAS Y S , and further illustrate the design on managing
multiple tasks w.r.t. to single task plans.
Single Task Plan. OFAS Y S accesses the task definition and task data through instructions, as intro-
duced in Sec. 3. To realize the instruction as viable computation, OFAS Y S parses the instructions into
task plans4 . In each plan, there is a model hierarchy, consisting of modality-specific preprocessors/-
postprocessors and adapters, as well as a modality-agnostic computation model. For an example, the
system first retrieves data specified by the slots and dispatches them to corresponding preprocessors
to covert them into common ML input types, e.g., tokens for texts and fbank features for audio.
Then, the preprocessed data are dispatched to the corresponding adapters for feature extraction, and
the output features are joined to form sequences of representations for the universal model. These
steps ensure a unified data format for the universal model but with reusable and composable data
processing pipelines. The universal model is namely a general module for fusing multimodal inputs
and generating outputs.As the inputs and the outputs are consistently being representation sequences,
the implementation of the universal model is highly versatile, regardless of the modality intricacies.
The outputs of the universal model is finally postprocessed by the adapters and postprocessors, in
order to generate content consistent with the input formats. Stage-wise components, including criteria
  4 We borrow the term plan from the logical/physical plan in database literature [30].




                                                                                7

## Page 8

Slot Type Adapter                         Encoder Decoder Preprocessor                  Postprocessor
          Embedding Lookup (Text)           3        3     text→token                   text←token
TEXT
          Embedding Lookup (Phone)          3        7     text→phone                   N/A
          Vision CNN/ViT                    3        7     image→image3d                N/A
IMAGE
          Embedding Lookup (Image Code)     3        3     image→code                   image←code
VIDEO     Vision CNN                        3        7     image→video4d                N/A
AUDIO     Acoustic CNN                      3        3     wave→fbank                   wave←fbank
MOTION    Linear Projection                 3        3     BVH→motion6d                 BVH←motion6d, GIF←motion6d
BOX       Embedding Lookup (Box Code)       3        3     bounding box→code            bounding box←code
STRUCT    Embedding Lookup (Text)           3        3     schema→token, sudoku→token   sudoku←token

                      Table 2: Modality support in terms of slot types in OFAS Y S .


and generators, provide support in training and inference, which have a variety of out-of-the-box
implementations. In this way, different multi-modal data can go through the system with consistent
inner interfaces to improve development efficiency.
Multi-Task Plan. In multitask learning, there are multiple such plans parsed from the instructions.
There are two problems to be dealt with: (a) how a single model is used with multiple plans and (b)
how multiple tasks are optimized and executed together. For the first problem, OFAS Y S shares the
trainable parameters of the adapters and the universal model by default, such that each parameter can
be optimized on as many examples as possible. To be specific, the modality-specific components are
shared across the same modality and the universal model is shared across all tasks. For the second
problem, the task scheduler is in charge of the management of task precedence and the optimization of
the execution details of multi-task workloads with two levels of abstraction. OFAS Y S automatically
combines all the plans to form a multi-task plan with a logical scheduler and then the workflow is
arranged on physical devices with a physical scheduler. More details are given in Sec. 4.6.

4.3    Slot-wise Multi-Modal Data Processing for Composable Task Definition

As mentioned in Sec. 4.1, with existing frameworks, one has to organize the data for preprocessing
differently w.r.t. each task, which is laborious and time-consuming. To address this issue, especially
for multi-modal data, OFAS Y S introduces slot-wise multi-modal processing realized by modality-
specific preprocessors, postprocessors, and adapters. They conduct data transformation and feature
extraction on a modality basis, which can be easily composed to define new multi-modal tasks.
To be specific, OFAS Y S includes a dispatcher that automatically sends the data in each slot to the
corresponding preprocessor/postprocessor and adapter, according to the slot type, i.e., its modality.
The relation between slot types and slot-wise components is shown in Tab. 2.
Take Task 1 in Fig. 2 as an example. The instruction is parsed as 5 slots: “[IMAGE]”, “Which
region does the text”, “[TEXT]”, “describes ?”, and “[BOX]”. The first slot is processed by the
image-specific preprocessors and adapters. The three ones after essentially represent texts, and they
are processed by the text-specific ones. The last one is processed by the ones for bounding boxes. By
default, OFAS Y S dispatches data to the processors of the corresponding modalities. This liberates
users from the manual work on task-level modality-specific data processing.
Preprocessor and Postprocessor provide the ability to convert data from raw format to common
machine learning data types and vice versa. Preprocessors take raw data as input, convert them into
the proper form, and then collate multiple data example in a mini-batch into batched data, preparing
for subsequent batch processing. Postprocessors convert model outputs to the original input format.
In most cases, a postprocessor perform an inverse process of the corresponding preprocessor. For
multiple slots of different modality in an instruction, OFAS Y S includes a “dispatcher” to better
manage the process. The dispatcher first applies the assigned preprocessor to the input data in
each slot, and then the slots are processed in groups to improve efficiency. The slots from different
examples are finally collated for batch processing in terms of their order in the instruction, e.g., the
data in the first image slot in the instruction from given examples are collated.
Adapter plays as the role of modality-specific feature extraction or representation learning. Adapters
build a consistent input/output interface that unifies the difference among modalities for the universal
model . Each “input adapter” takes the preprocessed data in the slot as input and outputs embed-
ding/representation sequences. Input adapters can also produce auxiliary data needed by the model,
e.g., positional embeddings in terms of self-attention biases [78]. If necessary, “output adapters”


                                                           8

## Page 9

are implemented as an inverse process of the input adapters. Similar to preprocessors, OFAS Y S
includes a dispatcher to manage the process. The dispatcher applies the adapter to the batched
preprocessed input and finally concatenates the representation sequences from slots to form the input
of the universal model. As adapters contain trainable parameters, to avoid unnecessary memory costs
in training, the adapters not used in the instructions are not initialized.
In existing application frameworks, the adapters in OFAS Y S are often considered as part of the
static overall model. However, adapters are by nature modality-specific and such practice limits the
flexibility of multi-task learning on new modalities and new tasks. Therefore, OFAS Y S disentangles
modality-specific model computation from the universal backbone model computation. Yet a new
problem arises that preprocessors/postprocessors and adapters are both modality-specific and one
may implement data processing in either component. The difference in design is that adapters work
on batched data and contain trainable parameters, which are saved in checkpoints.


4.4   Modality-Agnostic Computation with Unified Representations

As the modality-specific data processing resolves the difference among modalities, the core model
computation, namely the universal modal, can focus on the architecture design. OFAS Y S can
accommodate various universal model structures, including transformer-based sequence-to-sequence
models [93] like T5 [78], U-Net [84] for diffusion [39], decoder-only models like GPT [13, 21], etc.
The only requirement for the universal model is that it shall take an embedding sequence as input and
outputs another embedding sequence.
We currently provide a transformer-based encoder-decoder model as the default implementation
of the universal model. Recent progress in different fields have witnessed the potential of the
Transformer architecture becoming the universal framework, and sequence-to-sequence learning
might be a paradigm towards generalist models [4, 21, 82, 96, 102]. Both the encoder and the
decoder consist of Transformer blocks, each including self-attention, cross-attention, and point-wise
feed-forward network (FFN). Additionally, inspired by [97, 98], we implement a sparsely-activated
Mixture-of-Experts (MoE) model as an alternative.


4.5   Stage-wise Components

To build a complete computation task in training or inference, OFAS Y S provides several stage-
wise components, including criteria and generators. For each task, commonly-used criterions and
generators provided by the system can be specified accordingly in the instruction. In the stage
of training, the criterion computes the loss using the output of the above components and can be
automatically deducted from the instruction. In the stage of inference, the generator is interpreted
from the decoder slot in the instruction, which generates the final output with the help of output
adapters and postprocessors.
Criterion forwards data through the model and uses the output of pre-/post-processors and adapters
to calculate the loss for training. Several commonly used criteria are provided in OFAS Y S . For
example, CTC loss [36] that is commonly considered in the ASR task for speech models [7] can be
declared on encoder slots. For outputs that are in the form of discrete tokens, e.g., language tokens
and image tokens [31, 92], by default, decoder slots perform softmax cross entropy within each
associated vocabulary, similar to a language model. Besides token-level teacher forcing with the cross
entropy criterion, the system provides other flexible learning paradigms, such as sequence-level loss,
which supports reinforcement learning for action-reward tasks, and denoising diffusion probabilistic
modeling (DDPM) [39], one of the most commonly-used diffusion methods.
Generator is used to produce the final output using the model and provided data in inference.
Generators in OFAS Y S are separated into two categories according to the generation paradigm, i.e.,
the “auto-regressive generator” and the “diffusion generator” [39]. The auto-regressive generator
takes an auto-regressive approach to generation, which can be further divided into the discrete token
generator and the continuous feature generator. The diffusion generator performs generation in a
non-auto-regressive manner, where the model iteratively denoises the input to derive the output. The
provided implementation covers all the supported modalities in generation.


                                                  9

## Page 10

4.6   Flexible and Efficient Multi-Task Training with Schedulers

A critical challenge in multi-task learning is the scheduling of the tasks. In conventional practice,
users need to first implement the aforementioned procedures of data and model processing task
specifically, and then manually organize the training of multiple tasks with heuristic rules. For
example, in implementation, [96] mixes the logic of all tasks in the code. If users want to add more
tasks, they must be careful with the logic coupled with the previous tasks. The requirement in this
scenario is the decoupling of task definitions and an efficient scheduler to train them together.
In OFAS Y S , a task scheduler is responsible for training a model with multiple tasks. The execution
of multi-task training is conceptually divided into two levels of abstractions in OFAS Y S : the logical
scheduler manages the strategy to compute the overall loss among tasks for each optimization step,
while the physical scheduler determines how to partition and place the whole computation graph to
physical devices with limited distributed capacity.
For the logical scheduler, users can implement their own strategies, such as those in multi-task
learning [114] or continual learning [24] literature, to decide either the task optimization order or the
task importance. The default implementation provided by OFAS Y S is a weighted average of all task
losses, where users can adjust the task weight manually.
For the physical scheduler, efficient multi-modal multi-task training in distributed environments is
highly challenging [10]. To illustrate, each task may activate a sub-part of the whole model, especially
for the I/O adapters; the batch size and the sequence length of each task can also be different,
resulting in uneven workloads between tasks. OFAS Y S starts with a gradient accumulation-based
scheduler. In one optimization step, each task performs forward and backward processes separately
and accumulates gradients in the local device. Then, all devices reduce the gradients and update them
for a step of optimization. Its advantage is that with the same configuration of each task, such as
batch size and sequence length, the peak memory occupation of GPU devices can be the same as in
single-task training. This implementation also supports each task using a different batch size.

5     Application Example: The OFA+ Models
We train the generalist models, referred to as OFA+ (Generalist) and OFA+ (Generalist+MoE), which
can handle text, image, speech, video and motion data all-in-one for the first time, using OFAS Y S .
With the help of such a system, we conduct easy and fast investigation on multi-modal task-scaling as
well as model structure compositions with reliable performance.

5.1   Settings

Apart from models finetuned on each of the task, the OFA+ (Specialist) models, we train two versions
of generalist models as the validation of the system design and implementation which we call OFA+
(Generalist) and OFA+ (Generalist MoE).
The first model, OFA+ (Generalist), is of similar structure to OFA-base [96] and is initialized
from the pretrained checkpoints of OFA-base. It has 270 M parameters in total, of which 90 M
are modality-specific parameters. The second model, OFA+ (Generalist MoE), is also based on
OFA-base. Especially, the model structure is augmented with a sparsely-activated implementation
of the universal model. An existing similar implementation is VLMO [98], which distributes FFN
in transformer layers based on image and text at the bottom layer and visual language at the top
layer. Different from VLMO, we distribute FFN based on different modalities of the slot, such as
text, image, speech, video, and motion, at each layer in the encoder. There are 455 M parameters in
total, of which 275 M are modality-specific.
Both models are trained with 17 downstream tasks together involving data from 7 modalities. For
a detailed list of the task mixture, please refer to Appendix D. In evaluation, both models do not
go through task-specific finetuning. We report results on the validation sets, except for VQA v2,
where test-dev is commonly used as validation, and 2 tasks that do not come with validation set, i.e.,
grounded image captioning and text-to-motion synthesis.
For OFA+ (Generalist) and OFA+ (Generalist MoE), we use the AdamW [41] optimizer with
(β1 , β2 ) = (0.9, 0.999) and  = 1 × 10−8 to train the model. We set the peak learning rate to
3 × 10−4 , and apply a scheduler with linear decay with a warmup ratio of 0.01 to stabilize the


                                                   10

## Page 11

0.945
        1.00
                                                                                              0.90
                                                                                                                                                                      0.940
                                                                                                 0.85
                                                                                                                                                                          0.935
        0.95                                                                                  0.80
                                                                                         score                                                                    score
                                                                                                                                                                      0.930
                                                                                                 0.75
                                                                                                                                                                          0.925
        0.90                                                                                  0.70
                                                                                                                            ASR - OFA+ (Generalist)                   0.920                       TTS - OFA+ (Generalist)
                                                                                                 0.65                       ASR - OFA+ (Generalist MoE)                                           TTS - OFA+ (Generalist MoE)
                                                                                                   00    00   00      00       00      00        0
                                                                                                                                                00      000                 00    00   00   00      00      00     000     00   0
        0.85                                                                                     40      50   60    70       80      90       10      11                   40     50   60   70    80      90     10      11
                                                                                                                          step                                                                   step
score
        0.80                                                                                                  (a) ASR                                                                  (b) TTS
                                                                                                                                                                           0.96
                                          Text Summarization        ASR                                                                                                    0.94
        0.75                              Image Classification      Table to Text                 0.85
                                          Image Captioning          Text to SQL                                                                                            0.92
                                          Visual Entailment         TTS
                                          Visual Grounding          Video QA              score  0.80                                                              score   0.90
        0.70                              Video Classification      VQA                                                                                                    0.88
                                          Video Captioning          ImageGen                      0.75                                                                     0.86
                                          Instruction Tuning                                                   Video Classification - OFA+ (Generalist)                                      Video QA - OFA+ (Generalist)
                                                                                                               Video Classification - OFA+ (Generalist MoE)                0.84              Video QA - OFA+ (Generalist MoE)
          2000       4000   6000                8000             10000
                                   step                                                            00
                                                                                                  40
                                                                                                         00
                                                                                                         50
                                                                                                              00
                                                                                                              60     70
                                                                                                                       00
                                                                                                                             80
                                                                                                                               00
                                                                                                                                      90
                                                                                                                                        00
                                                                                                                                              10
                                                                                                                                                000
                                                                                                                                                       11
                                                                                                                                                         00   0
                                                                                                                                                                           40
                                                                                                                                                                             00   00
                                                                                                                                                                                  50
                                                                                                                                                                                       00
                                                                                                                                                                                       60
                                                                                                                                                                                            00
                                                                                                                                                                                            70
                                                                                                                                                                                                    00
                                                                                                                                                                                                   80     90
                                                                                                                                                                                                            00
                                                                                                                                                                                                                  10
                                                                                                                                                                                                                     0
                                                                                                                                                                                                                    00     00
                                                                                                                                                                                                                          11
                                                                                                                                                                                                                                0
                                                                                                                           step                                                                  step
Figure 3: Learning curves in terms of metrics                                             (c) Video Classification                                                                (d) Video QA
for OFA+ (Generalist). The y-axis represents
the percentage of the performance w.r.t. the cor-                                        Figure 4: Learning curves in terms of metrics for
responding specialist. The results of TTS and                                            OFA+ (Generalist) and OFA+ (Generalist MoE)
ASR are linearly transformed so that for all re-                                         on representative tasks. Arranged the same with
sults, higher is better. As we can see, different                                        Fig. 3. It can be seen that the MoE version con-
tasks have divergent learning speed and reach                                            verges faster and better in modalities such as
maximum performance at different steps.                                                  audio and video.


learning. For more detailed settings, such as batch size for each task, please refer to Tab. 4 in the
appendix. Both models are trained using 32 NVIDIA A100 80GB GPUs.

5.2            Results and Findings

We report results on 15 tasks used in our training setup to evaluate a single jointly-trained model. In
fact, to our knowledge, it is the first time that data from those 7 modalities are used together to train a
single model, thanks to the support from OFAS Y S .
In Fig. 3, we show the learning curves of different tasks in the OFA+ (Generalist) model. With the
monitoring support in OFAS Y S , we see that different tasks have divergent learning speed and may
reach maximum performance at different steps, given a vanilla implementation of the universal model.
In Fig. 4, we further compare the learning curves of generalist models on different universal model
structures. As we can see, OFA+ (Generalist MoE), which is slot-wise sparsely-activated, converges
faster and better than the other, regarding to the video and the audio tasks. OFAS Y S facilities such
investigation of model structures by only modifying the universal model implementation or the model
composition, while keeping the entire instruction set, i.e., tasks, fixed.
We compare the validation results between specialist models and generalist models in Tab. 3. The
OFA+ models trained on single tasks is referred to as OFA+ (Specialist). Note that due to the
differences in model sizes, the experimental results are not precisely comparable. Comparing
OFA+ (Generalist) and OFA+ (Generalist MoE), we can see that the latter performs much better on
vision-related tasks. The overall average score also understandably favors OFA+ (Generalist MoE).
With only 16 % parameters of the 15 task-finetuned specialist models, OFA+ (Generalist MoE) still
achieves 95 % of the specialists’ performance in average, showcasing the potential of multi-modal
task-scaling with OFAS Y S .
As the OFA+ (Generalist) and OFA+ (Generalist MoE) models have scaled the number of modalities
to a new level, there is currently no precisely-comparable models from other studies. The most
comparable method is Unified-IO [61] which conducts text and image tasks in a similar finetuning-
free manner to us. Compared to Unified-IO, generalist OFA+ models are trained on a different
mixture of tasks with more modalities and fewer vision-language tasks, also with substantially fewer
parameters. The results demonstrate the generalist models trained by OFAS Y S are better in terms of
performance on the overlapping tasks.
In all, in application to OFA+, OFAS Y S demonstrates evidently its functionality, scalability, and
flexibility. The functionality is validated by training and conducting inference using a number
of models on diverse tasks in single-task or multi-task settings. The full-fledged support allows


                                                                                    11

## Page 12

OFA+           OFA+              OFA+
                                                                                                                         UnifiedIO
    Tasks                  Datasets                       Metrics       (Specialist)   (Generalist)   (Generalist MoE)
                                                                       186 M × 15        270 M            455 M           776 M
    Text-only tasks
    Instruction Tuning     NaturalInstruction v2 [99]     R-L ↑             30.5         27.0              27.7              -
    Summarization          Gigaword [85]                  R-L ↑             34.2         34.7              34.0              -
    Image-related tasks
    Classification         ILSVRC [86]                    Acc ↑             83.3         72.6             79.0              -
    Visual Entailment      SNLI-VE [108]                  Acc ↑             88.9         85.8             86.2            86.1
    Captioning             COCO [20]                     CIDEr ↑           134.8        122.6            125.2           117.5
    Visual Grounding       RefCOCO [47, 112]            Acc@0.5 ↑           88.1         80.1             83.1              -
    VQA                    VQA v2 [35]                    Acc ↑             77.3         68.2             71.7            67.8
    Image Generation       COCO [20]                    CLIPSIM ↑            0.317        0.289            0.294            -
    Audio-related tasks
    ASR                    LibriSpeech [68]               WER ↓              7.5           8.5              8.1              -
    TTS                    LJSpeech [42]                   L↓                1.187         1.443            1.429            -
    Video-related tasks
    Classification         Kinetics400 [86]               Acc ↑             74.3         64.6              69.5              -
    Captioning             MSR-VTT [111]                 CIDEr ↑            70.8         59.1              63.0              -
    VQA                    MSR-VTT QA [110]               Acc ↑             42.1         41.7              40.0              -
    Structure-related tasks
    Table-to-Text           DART [66]                    BLEU ↑             51.2         50.9              50.9              -
    Text-to-SQL             Spider [113]                  EM ↑              45.7         39.2              40.5              -
                                              Average (Performance)        100 %          91 %             95 %              -
                                               Average (Model Size)        100 %          10 %             16 %              -

Table 3: Experimental results on OFA+ (Specialist), OFA+ (Generalist), and OFA+ (Generalist
MoE) according to the validation set (test-dev for VQA v2), with the exception of grounded image
captioning and text-to-motion synthesis, which lack validation sets. ↑ indicates the higher the better;
↓ indicate the lower the better. R-L stands for ROUGE-LCS [58], Acc@0.5 stands for accuracy
where IoU ≥ 0.5 is considered correct [112], and EM stands for accuracy where an exact match is
considered correct [115]. Results of Unified-IO are taken directly from [61].


meaningful exploration of generalist models beyond the language-vision or language-speech settings.
The scalability lies in the composition of 23 diverse tasks over 7 modalities with a consistent
declarative interface. They can theoretically be used to train a single model all together by reusing
instructions even without writing new code. The flexibility is shown by the two versions of OFA+
(Generalist): the computation pipeline is decoupled reasonably enough for one to focus research
on a part of the whole system. For example, one can focus on model structures w.r.t. modality by
modifying only the universal model, without worrying breaking data processing pipelines.

6      Conclusion and Future Work
As generalist models attract increasing interests, the lack of designated system and library for multi-
modal multi-task stands out as an obstacle in the path for rapid growth. OFAS Y S is developed
to match the need in multi-modal multi-task learning of extreme modality and task scaling. With
OFAS Y S , it is easy to (a) rapidly introduce new multi-modal tasks by defining a declarative instruction
in a single line of code, and (b) easily introduce, reuse, and customize modality-specific components.
The functionality is realized by a carefully-designed library structure that decouples the complexity of
multi-modal multi-task learning into a hierarchy of components. We train a series of models named
OFA+, using OFAS Y S , and show that it is achievable for a generalist model to understand data from
more modalities and perform promisingly. In all, we hope OFAS Y S would push forward the research
in multi-modal multi-task learning and facilitate the construction of generalist models that are even
more general.
In the current development phase, we focus on the functionality of the instruction interface and the
system completeness and correctness, including but not limited to offering as many as possible slot
types and task examples, and a smooth training and inference experience. In addition, although
OFAS Y S is designed with generalist models in mind, the design of the declarative interface and
the hierarchy of reusable components also streamline machine learning research on single tasks.
However, there are still many areas where OFAS Y S can be improved. For example, as related research
progresses rapidly, e.g., the development of diffusion-based models, we actively explore appropriate


                                                                      12

## Page 13

ways to unify them with the system but have to leave the accommodation of U-Net model structures to
the future. The emergence of new learning paradigms, e.g., multi-modal in-context learning through
interleaved image-text data, also presents challenges that are currently being addressed. Nonetheless,
we feel that in the current state OFAS Y S can already serve as a concrete platform for future algorithm
research and we are more than happy to share our efforts with the community.


A     Advanced Usage

In Sec. 2, we illustrate the high-level basic usage of OFAS Y S . As we can see, a multi-modal task
can be defined in a single line of code, which facilities task scaling via comprehensive default
implementations. However, it is often one’s desire to control the system with finer-granularity.
OFAS Y S provides two ways to achieve this goal, the YAML configuration that introduces structured
parameters to instructions and a conventional imperative interface to programmatically define common
procedures in computation pipelines. The first option is discussed in Appendices A.1 and A.2; and
the second option is summarized in Appendix A.3.

A.1     Multi-Task Training with Instructions

Although it is straight-forward to use instructions directly in code, to achieve better reusability in
training, OFAS Y S can be also configured via configuration files. In experimentation, the configu-
rations of different tasks, models, and trainers can be easily combined to build a new multi-modal
multi-task learning system. OFAS Y S organizes the training configuration files consistent with the
routine in Sec. 2. The configuration files adopt the YAML format5 , which is human friendly and
suitable for structured data.

A.1.1    Tasks
For tasks, the configuration file should at least contain the instruction section and the dataset section.
An example file for the captioning task is given in the following:

# caption.yaml
instruction:
  - '[IMAGE:img] please use a short line to describe the image. -> [TEXT:cap]'
  - '[IMAGE:img] what does the image describe? -> [TEXT:cap]'

dataset:
  train_data: coco_2014/train
  valid_data: coco_2014/valid
  update_freq: 2
  micro_batch_size: 8

preprocess:
  image:
    patch_image_size: 480
  text:
    max_src_length: 128
    max_tgt_length: 20

criterion:
  label_smoothed_cross_entropy:
    label_smoothing: 0.1

evaluation:
  metrics:
    cider:
      target_field: cap
  generator_args: '{"beam":5,"max_len_b":16,"no_repeat_ngram_size":3}'


This configuration file presents a more structured view of the task pipeline components and showcases
several advanced usage of OFAS Y S , compared to Sec. 2, where all default values are used.
    5 https://github.com/yaml/yaml-spec




                                                   13

## Page 14

First, it can be seen that multiple instructions can be specified for a dataset. For each example in
the dataset, OFAS Y S currently randomly samples an instruction according to a uniform distribution.
However, it is also required that the instructions should be “collation-compatible”, which means they
should have the same number of slots and the sequence of slot types should be exactly the same.
Second, the dataset section specifies the paths of data used in training. As there are compli-
cations in declaratively describing how to construct the dataset, the data paths in configuration
files should be either a HuggingFace Dataset spec, or a URI to a Tab-separated Values (tsv) file.
The URI can be a local file path (optionally starting with file://) or a remote file path (where
the protocol is a must). The tsv file should have a header and is parsed and processed as a
torch.utils.data.IterableDataset. The dataset section also includes hyper-parameters
in training the task, such as micro_batch_size and update_freq. The former is the per GPU
batch size, and the latter is for gradient accumulation. Although they are related to optimization, they
are included to streamline task composition in multi-task training. For more details, please refer to
the documentation of OFAS Y S .
Finally, there are optional configurations for task-specific pipelines. Slots of the same type share
common preprocessor, postprocessor, and adapter configurations by default. These can be adjusted in
the preprocess and the adapter sections. For example, the max_src_length sets the maximum
length of every encoder TEXT slot to 128. The criterion used to obtain the loss can be automatically
deducted from the instructions, which is the criterion based on cross entropy most of the time. A
common usage is to add label smoothing normalization to the cross entropy, which is shown in the
preceding example. The evaluation section tells how the performance of the task on this dataset can
be evaluated. The generator_args is for the generator in inference to obtain the prediction and
the metric section can include multiple metrics to evaluate the prediction against the ground truth in
target_field.
For your information, the name in each section, e.g., image and text in preprocess,
label_smoothed_cross_entropy in criterion, and cider in metrics, is associated with
the implementation via a hierarchical configuration registry. For a complete list of supported variants,
please refer to the OFAS Y S documentation.
The configuration file can be used to initialize a task with a dataset in one step:

from ofasys import Task
task = Task.from_yaml("caption.yaml")


There are 23 readily-available task configuration files at the time of writing this manuscript. Please
see Appendix C for reference.

A.1.2   Universal Models
For universal models, the default configuration covers all aspects and no user input is required. The
following file customizes the model implementation for all tasks:

# model.yaml
model:
  arch: large
  use_fused: true
  freeze_encoder_embedding: true
  freeze_decoder_embedding: true
  encoder_drop_path_rate: 0.2
  decoder_drop_path_rate: 0.2
  layernorm_position: true


The arch specifies a set of configuration for model architecture, e.g., embedding dimension and
number of layers. The rest parameters further finetune the structure. For example, use_fused
makes OFAS Y S use fused CUDA kernel implementation for certain modules to improve computa-
tion performance on GPU devides. Encoder and decoder computation in training is adjusted via
freeze_*_embedding and *_drop_path_rate, which indicates the adapters in the models
are not optimized and a drop path normalization is used for both the encoder and the decoder. For
complete configurable options, please also refer to the OFAS Y S documentation.


                                                   14

## Page 15

The model can be initialized from files similarly to tasks:

from ofasys import GeneralistModel
model = GeneralistModel.from_yaml("model.yaml")


It should be well known that every tasks would share the same universal model structure.

A.1.3    Trainer
The trainer implements logistics in multi-task training. An example configuration file is given in the
following:

# trainer_conf.yaml
common:
    fp16: true
    fp16_scale_window: 512
    log_interval: 10

distributed_training:
    find_unused_parameters: true

optimization:
    max_update: 10000
    clip_norm: 1.0
    lr: [1e-5]
    sentence_avg: false

optimizer:
    adam_betas: [0.9, 0.999]
    adam_eps: 1e-08
    weight_decay: 0.01

lr_scheduler:
    warmup_ratio: 0.06


The common section includes configuration for overall computation, profiler and monitor. The rest
sections configure parameter optimization and others.
Considering memory efficiency, all tasks share a common optimizer and thus the same learning rate
schedule, as most optimizers for multi-modal training estimate gradient momentums which diverge
with different learning rates. Currently, the default optimizer is AdamW [41] and the default learning
rate scheduler is based on linear decay with warmup [60]. The options are being actively extended.
The trainer can be initialized as
from ofasys import Trainer
trainer = Trainer.from_yaml("trainer_conf.yaml")


OFAS Y S also includes a launch script to conveniently combine the YAML configuration files in
training. The launch script also wraps distributed training, which is highly environment-dependent.
For related usage, please refer to the OFAS Y S documentation.

A.2     Inference with Instruction

As tasks are expressed as instructions, OFAS Y S supports task-agnostic inference using the trained
models, which includes conducting novel multi-modal tasks.
As prerequisite, inference needs a pretrained model checkpoint. Especially the modality-related
structures need training, if the modality is desired in inference.

from ofasys import OFASys
model = OFASys.from_pretrained('my-awesome-checkpoint.pt')
# Inference for image captioning
instruction = '[IMAGE:img] what does the image describe? -> [TEXT:cap]'
data = {'img': 'image_1.jpg'}


                                                  15

## Page 16

output = model.inference(instruction, data=data)
 print(output.text) # the caption


As we can see, one only need to pass the instruction and the data for inference. The model checkpoints
saved by OFAS Y S keep all the training configurations so there is no need to include them again.
Although the instruction is preferably similar to the ones used in training, there is no strict enforcement
from the library side. The results can be retrieved with the slot type being the key.
OFAS Y S also provides convenience methods to save BOX and MOTION output data. More inference
examples are shown below:
Image Grounding (Auto-Regressive Token Generator):

 instruction = '[IMAGE:img] which region does the text " [TEXT:cap] " describe? ->
 ,→  [BOX:region_coord]'
 data = {'img': 'image_1.jpg', 'cap': 'hand'}
 output = model.inference(template, data=data)
 output.save_box('output_with_bbox.jpg')


Automatic Speech Recognition (Auto-Regressive Token Generator):

 instruction = '[AUDIO:wav] what is the text corresponding to the voice? ->
 ,→  [TEXT:txt]'
 data = {'wav': 'audio.flac'}
 output = model.inference(template, data=data)
 print(output.text)
 # nor is mister quilters manner less interesting
 # than his matter


Text-to-Motion Synthesis (Diffusion Generator):

 instruction = 'motion capture: [TEXT:text] -> [MOTION:bvh_frames]'
 data = {'text': 'run then jump'}
 output = model.inference(template, data=data)
 output.save_as_gif('run_jump.gif')


A.3   Extensibility and Interoperability

Apart from the declarative user interface, OFAS Y S provides an imperative user interface aiming
for extensibility. Users can easily build experiments with their new ideas by extending “base
classes”. To integrate the custom components into the system, one needs to use the decorator
@register_config. For detailed how-to tutorials, please refer to the OFAS Y S documentation.

Adding Task-Specific Data Processing Methods Although the modality presets can cover many
of the data processing needs, one can further customize the data processing operations by extending
the base class BaseTask with their own preprocessing/postprocessing logic. Those functions are
called before/after the system preprocessor/postprocessor.

Adding New Modality/Slot Type For adding new modality, one needs to implement a preprocessor
and an adapter at the minimum. Preprocessors should extend the SafeBasePreprocess class,
which contains a sanity check for the inputs. Adapters should extend the BaseAdapter class,
which extends torch.nn.Module. The main difference between preprocessors/postprocessors
and adapters from the library side is that adapters can be trained together with the model and their
parameters must be saved in the model checkpoints.

B     Modality Suport
OFAS Y S provides 7 presets for TEXT, IMAGE, VIDEO, AUDIO, BOX, STRUCT, and MOTION
modality slots. Please note that the slots are categorized by its raw input data modality, not the
transformed inner data modality.


                                                   16

## Page 17

B.1   TEXT

TEXT is the most common slot type, as many other forms of structural data can be transformed
into/from text, e.g., category labels and table schemas. The default preprocessor conducts (sub-
)tokenization using GPT2BPE [77] and can apply masking for masked language modeling. There is
another preprocessor that can transform text to phone used in audio tasks. The default postprocessor
decodes tokens into text losslessly, as GPT2BPE is whitespace-aware. The adapter encodes and
decodes the token or phone sequence using text embeddings or phone embeddings. As adapters of
the same type share parameters, for sequence-to-sequence learning, it means source input embedding,
target input embedding, and target output embedding are all shared. The available training objectives
include MLE, SCST, and InfoNCE. As tokens are discrete, the currently supported generator is the
auto-regressive token generator.

B.2   IMAGE

IMAGE is another common slot type containing visual spatial data in different formats. The default
preprocessor provides a simple series of transformations, such as resizing and normalization, to
convert raw image data into the tensor format. We also provide a more complex preprocessor, which
contains several data augmentation steps. IMAGE slot uses postprocessor only in image generation
tasks and we use VQ-GAN [31] to convert discrete code sequence back to images. We provide
ResNet [38] and ViT [29] as image adapters for encoder slots. For the decoder slot in image generation
task, we use VQ-GAN to encode images into discrete code sequences. The available training objective
is MLE using cross-entropy loss for image codes. Similar to TEXT, we use auto-regressive token
generator to generate the discrete image code sequence.

B.3   VIDEO

VIDEO is a slot type for consecutive image frames extracted from a video, i.e., tempo-spatial data.
The default preprocessor can decode the video and extract frames using a specified downsampling
rate. It also supports data augmentations, following MViT [33] and PySlowFast [32]. Currently,
VIDEO can be only used as encoder slots. The adapter builds upon and reuses pretrained weights
of the IMAGE adapter (ViT or ResNet) to encode each frame, and concatenate them to a sequence
of representation vectors. The available training objectives include MLE and SCST. The VIDEO
slot currently does not has a postprocessor or a generator. However, it is possible to cast the video
generation task as image generation task: reuse the auto-regressive discrete generator to generate
a single video frame and append the frame to the source; by repeating this step, we can generate a
video.

B.4   AUDIO

AUDIO is a slot type for sound features in the time and frequency domains. The default preprocessor
can extract the log Mel-filterbank features from raw audio waveform. For robust speech pprocessing,
techniques including (a) volume normalization and (b) cepstral mean and variance normalization
(CMVN) [74] can be applied. Besides, specAugment [70] and speed perturbation [48] are employed
for data augmentation. AUDIO uses a postprocessor only in generation tasks, where we transform the
predicted mel spectrograms to waveform via a vocoder, i.e., HiFi-GAN [49]. Currently, the adapter
can operate on log Mel-filterbank features. In the encoder slots, the AUDIO input adapter consists of
a CNN for downsampling and a transformer network for contextutal representation learning. In the
decoder slots, it employs a fully-connected network as the input adapter and a CNN as the output
adapter following Tacotron2 [89]. The available training objectives include MSE of mel spectrograms
and cross-entropy loss on the stop probability for speech synthesis. We utilize an auto-regressive
feature generator for speech generation since fbank features are continuous.

B.5   BOX

BOX is a slot type for processing bounding boxes in region-like tasks (e.g., object detection, grounded
captioning, and visual grounding). The default preprocessor can quantize the continuous corner
coordinates (top-left and bottom-right) of the bounding box to discrete box tokens hx1 , y1 , x2 , y2 i [18].
The preprocessor allows the user to set the range of discrete values to control the granularity. BOX


                                                    17

## Page 18

implements a postprocessor to recover the continuous corner coordinates from box tokens, so users
can visualize the bounding boxes on the image. Since the coordinates have been converted to discrete
box tokens, the TEXT adapter can be also used to encode the tokens into a sequence of embeddings.
The available training objective is MLE. As box tokens are discrete, the currently-supported generator
is the auto-regressive token generator.

B.6     STRUCT

Structural data, such as databases, tables, grids, graphs, and trees, is widely used in many areas,
e.g., knowledge graph and protein structure. STRUCT is the slot for structural data, and currently, it
supports table and database data. Inspired by UnifiedSKG [109], the default preprocessor transforms
the structural data into sequential text data. For tables of small sizes, the preprocessor flattens the
whole table into a sequence, using “:” to distinct each column and “|” to distinct each row. For tables
of large sizes or database schemas, the preprocessor only extracts the schemas information with a
few mentioned row names from the instructions. Since STRUCT is only used as generation target
in sudoku, we implement a text-to-sudoku postprocessor. Since the structural data are converted
to text, the TEXT adapter can be used to encode the text tokens into a sequence of embeddings.
The available training objective is MLE. As the transformed text tokens are discrete, the currently
supported generator is the auto-regressive token generator.

B.7     MOTION

Human motion, the MOTION modality, is common in 3D character animation, robotics, and human
behavior understanding. We implement the “motion_6d” preprocessor for motion data. It reads a
BVH file, which is a motion capture data format commonly used by the industry to describe a clip of
motion, and converts the BVH file into a floating-point number (float) array of shape [n, 6 + 6m],
where n is the number of frames and m is the number of joints. Each frame describes the pose at
that moment, which includes 3 floats describing the root joint’s 3D position, another 3 floats for
the body’s velocity, and 6m floats corresponding to all the joints’ rotations. Note that we convert
each 3 × 3 rotation matrix into its 6D vector representation [117] to ease learning. The “motion_6d”
adapter employs linear projection to align the dimension of the data and the universal model. By
default, we use a criterion and a generator suitable for measuring the generation error of a continuous
signal to handle motion data, i.e., the denoising diffusion probabilistic modeling (DDPM) [39] loss
and its corresponding generator. DDPM requires the adapter to handle the step information of DDPM,
where the step information can also be understood as the strength of the noise for data corruption.
The adapter incorporates this step information by adding a step embedding to the token embeddings,
similar to how position embeddings are usually implemented.

C     Task Examples

OFAS Y S currently includes 23 example tasks with default configurations. In the following, we
summarize the default settings for those tasks.

C.1     Text-Only Tasks

C.1.1    Text Understanding (GLUE)
Task Introduction: GLUE [95] is a benchmark for text understanding, which casts multiple
datasets into a unified sentence classification form. The tasks/datasets include the Corpus of Linguistic
Acceptability (CoLA) [100], the Stanford Sentiment Treebank (SST-2) [90], Microsoft Research
Paraphrase Corpus (MRPC) [28], Semantic Textual Similarity Benchmark (STS-B) [16], Quora
Question Pairs (QQP) [43], MultiNLI (MNLI) [12, 105], Question NLI (QNLI) [25, 79, 104],
Recognizing Textual Entailment (RTE) [9, 11, 23, 34], and Winograd NLI (WNLI) [53]. A majority
of the original datasets are cast as natural lanugage inference (NLI) tasks (identifying entailment,
neutral, contrast relationships) or binary classification tasks (yes/no). The evaluation metric is
Matthew’s Correlation Coefficient [63] for CoLA, Pearson’s and Spearman’s Correlation Coefficient
for STS-B, and accuracy for the rest. The overall score for this task in evaluation is commonly the
arithmetic average over the 8 tasks without WNLI [26]. Please note that currently OFAS Y S is not


                                                   18

## Page 19

able to support regression tasks in GLUE, i.e., STS-B, which will be addressed soon, as there are no
technical obstacles.

Default Instruction: The default instructions for this task are as follows:
CoLA:
is the text "[TEXT:s]" grammatically correct? -> is the text "[TEXT:s,no_loss]"
,→ grammatically correct? [TEXT:label,closed_set]


SST-2:
is the sentiment of text "[TEXT:s]" positive or negative? -> is the sentiment of
,→ text "[TEXT:s,no_loss]" positive or negative? [TEXT:label,closed_set]


QQP:
is question "[TEXT:q1]" and question "[TEXT:q2]" equivalent? -> is question "[
,→ TEXT:q1,no_loss]" and question "[TEXT:q2,no_loss]" equivalent? [TEXT:label,
,→ closed_set]


MRPC:
does text1 "[TEXT:s1]" and text2 "[TEXT:s2]" have the same semantics? -> does
,→ text1 "[TEXT:s1,no_loss]" and text2 "[TEXT:s2,no_loss]" have the same semantics
,→ ? [TEXT:label,closed_set]


MNLI:
can text1 [TEXT:s1] imply text2 [TEXT:s2]? -> can text1 [TEXT:s1,no_loss] imply
,→ text2 [TEXT:s2,no_loss]? [TEXT:label,closed_set]


QNLI:
does "[TEXT:s]" contain the answer to question "[TEXT:q]"? -> does "[TEXT:s,
,→ no_loss]" contain the answer to question "[TEXT:q,no_loss]"? [TEXT:label,
,→ closed_set]


RTE:
can text1 "[TEXT:s1]" imply text2 "[TEXT:s2]"? -> can text1 "[TEXT:s1,no_loss]"
,→ imply text2 "[TEXT:s2,no_loss]"? [TEXT:label,closed_set]


The input sentence(s) are repeated for better performance, as observed in [96]. no_loss indicates
the repeated input sentences do not have targets in computing the loss. The generator in inference is
the sequence generator with the token space constrained to a dataset-specific space via closed_set.

C.1.2    Text Summarization (Gigaword)
Task Introduction: Text summarization is a natural language generation task, where the model
should produce a piece of concise text that covers the main points of the given text. OFAS Y S currently
evaluates text summarization on Gigaword, following related work [85]. Gigaword for summarization
is a naturally-annotated dataset consisting of news articles, where the first sentence of the article is
regarded as the summary for the rest of the first paragraph. The evaluation metric is ROUGE [58].
Especially, we report ROUGE-L (R-L) in this paper.

Default Instruction: The default instruction for this task is as follows:
what is the summary of article " [TEXT:src] "? -> [TEXT:tgt,noise_ratio=0.2]


The noise_ratio is passed to the preprocessor, which randomly replaces tokens with the specified
rate in the target output.


                                                  19

## Page 20

C.1.3    Natural-Instructions v2
Task Introduction: Natural-Instructions v2 [99] is a benchmark of over 1600 diverse language
tasks which evaluates generalization across language tasks by leveraging their language instructions.
It covers over 70 distinct task types, such as tagging, in-filling and rewriting. These tasks are collected
with contributions of NLP practitioners in the community and through an iterative peer review process
to ensure their quality. Natural-Instructions v2 consists of a variety of language tasks and instructions
that describe them in plain language. Each sample contains four fields. Instruction defines a given
task in plain language. This involves a complete definition of how an input text (e.g., a sentence or a
document) is expected to be mapped to an output text. Examples are samples of inputs and correct or
wrong outputs to them, along with a short explanation for each. On average, each sample contains 2.8
positive and 2.4 negative examples. Src and tgt are a large collection of input-output pairs for each
task. Since this benchmark contains a large collection of tasks, we split the tasks into two subsets:
one subset for evaluation and the remaining ones which can be used for supervision. For evaluation
tasks, specifically, we fix a manually-selected collection of 12 categories that represent 154 tasks. We
report ROUGE-L [58] for aggregated performance results across a variety of tasks which is a soft
string overlap metric that can be applied to a wide range of text generation tasks.

Default Instruction: The default instruction for this task is as follows:
[TEXT:instruction] [TEXT:examples] [TEXT:src] -> [TEXT:tgt,max_length=128]


The maximum input length is set to 1024 and the output max_length is set to 128.

C.1.4    Text Infilling
Task introduction: Self-supervised learning in natural language processing can belong to various
forms. In OFAS Y S , we give an example for the most basic form of self-supervised learning for
sequence-to-sequence models, that is, text-infilling, in a similar manner to BART [54]. For this task,
the tokens in the input text is randomly replaced with a special mask token, and the model should
recover the input text as the output. In our experiments, the data is obtained from English Wikipedia.
This task is designed for pretraining only.

Default instruction: The default instruction for this task is as follows:
what is the complete text of "[TEXT:text,mask_ratio=0.3]"? -> [TEXT:text]


The mask_ratio is passed to the preprocessor, which randomly replaces input tokens with a special
mask token.

C.2     Image-Related Tasks

C.2.1    Image Classification (ILSVRC-2012)
Task Introduction: Image classification task requires the model to predict the correct category for
the input image. We evaluate our model on the ILSVRC-2012 ImageNet dataset [86]. The dataset
contains 1 k image categories and around 1.3 M images. Each image is manually annotated with one
category label among the 1 k candidates. We report the top-1 accuracy on the test set of 50 k images.

Default Instruction: The default instruction for this task is as follows:
[IMAGE:image,preprocess=imagenet] what does the image describe? -> [
,→ TEXT:label_name,closed_set]


The input image resolution is set to 480. For the input image, we specify a special ImageNet
preprocessor to activate the dataset-specific image augmentation on training samples. Specifically,
following [8], we employ the same random resize cropping, random flipping, RandAug [22] and
random erasing [116] as data augmentation strategies on the training images. For the decoder slot,
we add the specification closed_set to constrain the text output into the 1K candidate category
names.


                                                   20

## Page 21

C.2.2   Image Captioning (COCO Captions)
Task Introduction: Image captioning requires the model to generate a descriptive text for an
image. We evaluate the multi-modal generation capability of OFAS Y S on the most widely used
COCO Caption dataset [20]. Following previous works [5, 96], We report CIDEr [94] scores on the
Karparthy test split [45].

Default Instruction: The default instruction for this task is as follows:
[IMAGE:img] what does the image describe? -> [TEXT:cap]


C.2.3   Visual Entailment (SNLI-VE)
Task Introduction: Visual entailment (VE) [108] is similar to textual entailment. It changes the
premise from the text to the image, and judges whether the images matches the sentence. SNLI-VE
is a data set of VE tasks which gives images, image captions and premises, and requires the model to
judge the relationship between images and premises, and gives one of three outcomes: entailment,
neutral, and contradiction.

Default Instruction: The default instruction for this task is as follows:
[IMAGE:img] can image and text1 "[TEXT:cap]" imply text2 "[TEXT:hyp]"? -> can
,→ image and text1 "[TEXT:cap,no_loss]" imply text2 "[TEXT:hyp,no_loss]"? [
,→ TEXT:label,closed_set]

The pattern is similar to MNLI task, where the encoder text is repeated in the decoder. The input
image resolution is resized to 480 × 480 by default.

C.2.4   Visual Question Answering (VQA v2)
Task Introduction: Visual question answering (VQA) requires the model to answer questions
based on the information of the given image [6, 35]. We finetune our pretrained model on the dataset
VQA v2 [35]. We evaluate the performance by calculating accuracy.

Default Instruction: The default instruction for this task is as follows:
[IMAGE:image] [TEXT:question] -> [TEXT:answer,closed_set]

The resolution of the input images is 480 × 480. The generated string is constrained to a
closed_set, similar to the formulation of classification tasks.

C.2.5   Visual Grounding (RefCOCO)
Task Introduction: Visual grounding requires the model to locate an image region based on a
textual description. OFAS Y S formulates this task as a sequence-to-sequence generation task. The
model takes a text and an image as input and generates a sequence of box tokens in an autoregressive
manner. We perform experiments on RefCOCO [47, 112]. The standard metric Acc@0.5 is reported
on the corresponding validation set, that is, a bounding box is considered correct if IoU ≥ 0.5 with
the ground truth.

Default Instruction: The default instruction for this task is as follows:
[IMAGE:img] which region does the text "[TEXT:cap]" describe? -> [BOX:region_coord
,→ ]


C.2.6   Grounded Image Captioning
Task Introduction: Grounded image captioning is the inverse task of visual grounding. Given
an image and a region, the model is required to generate a description about the region. We use
RefCOCO, RefCOCO+, RefCOCOg, and Visual Genome [50] as the pretraining datasets for this
task. This task is supposed to used in multi-task learning only and no inference support is currently
included.


                                                 21

## Page 22

Default Instruction: The default instruction for this task is as follows:
[IMAGE:img] what does the region describe? region [BOX:region_coord] -> [TEXT:cap]



C.2.7   Object Detection
Task Introduction: Object detection is a common vision task that requires a model to recognize
all objects in the image and localize their regions. We use OpenImages [51], Object365 [88], Visual
Genome [50], and COCO [20] as the pretraining datasets for this task. This task is supposed to used
in multi-task learning only and no inference support is currently included.

Default Instruction: The default instruction for this task is as follows:
[IMAGE:img] what are the objects in the image? -> [ [BOX] [TEXT] ]*


As the output is of variable lengths, a specific instruction parsing method is implemented via the
build_instruction method. The “[]*” notation is parsed to the actual number of the bounding
boxes for a training example.

C.2.8   Image Infilling
Task Introduction: Image infilling task has been proved an effective task for both image and
multi-modal pretraining [8, 37, 96]. We mask the middle part of the raw images as input, and
expect the model to restore the masked part from the corrupted input by generating the discrete codes
produced by VQ-GAN models. This self-supervised task is designed for multi-task pretraining only.

Default Instruction: The default instruction for this task is as follows:
what is the complete image of "[IMAGE:img,mask_ratio=0.5]"? -> [IMAGE,
,→ preprocessor=image_vqgan,adapter=image_vqgan]


The input is the representation from the image pixels. The input image resolution is set to 256 × 256
and we mask the central 128 × 128 part. The attribute mask_ratio is added to set the mask ratio
of the image. Following [96], the target output is a seqeunce of discrete image codes generated by
VQ-GAN [31]. The output length in inference is fixed to 256 (16 × 16), according to the image
resolution and the compression ratio of VQGAN.

C.2.9   Image Generation (COCO Captions)
Task Introduction: Text-to-Image generation has become a task that has attracted more and more
attention of researchers as it demonstrates the excellent creation of neural network models [27, 80, 83].
Similar to Image Infilling task, we use a VQ-GAN model to convert images into discrete codes,
so that the sequence generator can generate a complete image by generating the code sequence
autoregressively. We train our model on the train split of the MS COCO dataset and evaluate our
model on the test split by randomly sampling 30 000 images. As for evaluation, following previous
works [40, 96, 107], we use CLIP Similarity Score (CLIPSIM) to evaluate the semantic similarity
between the query text and the generated images.

Default Instruction: The default instruction for this task is as follows:
what is the complete image? caption: "[TEXT:cap]"? -> [IMAGE,
,→ preprocessor=image_vqgan,adapter=image_vqgan]


We use the similar instruction and configuration like image infilling task to define the image generation
task. The main difference is that we use text instead of masked images as the input. In inference, the
output image resolution is set to 256 × 256, so the output length is 1024 (32 × 32) with respect to the
compression ratio of VQ-GAN.


                                                   22

## Page 23

C.3     Video-Related Tasks

C.3.1    Video Classification (Kinetics-400)
Task Introduction: The video classification task is a fundamental task in the field of video under-
standing where the model needs to predict the label for a given video clip. We evaluate our model
on the Kinetics-400 dataset [46], which contains 300 k video clips from 400 classes. We report the
accuracy on the val split of the Kinetics-400 dataset.

Default Instruction: The default instruction for this task is as follows:
[VIDEO:video] what does the video describe? -> [TEXT:label_name,closed_set]


We follow MViT [33] for video data augmentation, which is incorporated into the VIDEO preproces-
sor.

C.3.2    Video Captioning (MSR-VTT)
Task Introduction: The video captioning task requires the model to generate a textual description
for a given video clip. We evaluate the proposed method on MSR-VTT caption dataset [111], which
contains 10 k video clips 200 k descriptions of the videos. Following [59], we report CIDEr [94]
scores on the val split of the MSR-VTT dataset.

Default Instruction: The default instruction for this task is as follows:
[VIDEO:video] what does the video describe? -> [TEXT:cap]


All data augmentation for videos are disabled except for the random flip.

C.3.3    Video Question Answering (MSR-VTT QA)
Task Introduction: The video captioning task requires the model to generate a answer for a given
video clip and a question related to that video clip. We evaluate the proposed method on MSR-VTT
QA dataset [110], which contains question-answer pairs extracted from the original MSR-VTT
dataset [111]. We report the accuracy on the val split of MSR-VTT QA dataset.

Default Instruction: The default instruction for this task is as follows:
[VIDEO:video] [TEXT:question] -> [TEXT:answer,is_label]


We follow MViT [33] for video data augmentation.

C.4     Audio-Related Tasks

C.4.1    Automatic Speech Recognition
Task Introduction: Automatic Speech Recognition (ASR) is the task of converting speech into
sequences of discrete semantic tokens. We evaluate our model on the Librispeech [68] and AISHELL-
1 [14] dataset. The Librispeech dataset contains 1000 hours of speech in English sampled at 16 kHz.
The AISHELL-1 dataset contains 178 hours of Mandarin speech sampled at 16 kHz.

Default Instruction: The default instruction for this task is as follows:
[AUDIO:wav] what is the text corresponding to the voice? -> [TEXT:text]


To achieve better performance, the criterion for this tasks include an additional Connectionist
Temporal Classification (CTC) [101] loss alongside the sequence-to-sequence loss. Specifically, we
input the encoder output matrix X and the target sequence Y for CTC loss, which computes P (Y |X)
by summing over the probability of all possible alignments between the two and maximizes the
probability of P (Y |X).


                                                23

## Page 24

C.4.2    Text-to-Speech
Task Introduction: Text-to-speech (TTS) is the task of generating speech from input text. We
evaluate our model on the LJSpeech [42] and BZNSYP6 datasets. The LJSpeech dataset contains 24
hours of English audio of a single speaker reading passages with a sample rate of 22 050 Hz. The
BZNSYP dataset includes 12 hours of Mandarin audio sampled at 48 kHz from a single speaker.

Default Instruction: The default instruction for this task is as follows:
[TEXT:text,preprocessor=text_to_phone] what is the voice corresponding to the text
,→ ? -> [AUDIO:fbank,adapter=audio_tgt_fbank]


OFAS Y S converts original text into phonemes, then take phonemes as model input and output mel
spectrograms. In inference, we use a well-trained vocoder HiFi-GAN [49] to transform the predicted
mel spectrograms to the waveform.

C.5     Structural Data–Related Tasks

C.5.1    Text-to-SQL (Spider)
Task Introduction: Text-to-SQL could be considered as a semantic parsing task, which aims to
generate executable SQL codes according to the question text and the information of corresponding
database. In this task, model is supposed to not only truly understand the question text and database
but also generate a SQL format code to solve the question. We conduct our experiments on Spider
dataset [113], which contain different complex SQL queries and different complex database in
different domains. It consists of 10 181 questions and 5693 unique complex SQL queries on 200
databases with multiple tables, covering 138 different domains. Some questions in the dataset is
supposed to answer by cross-domain and cross-database semantic parsing problems. We use Exact
Matching metric, measuring whether the generated SQL code as a whole is equivalent to the label SQL
query. Following previous Text-to-SQL studies [115], we first decompose the SQL of both prediction
and ground truth as bags of several components (SELECT, WHERE, GROUP BY, ORDER BY,
KEYWORDS) and sub-components. The generated SQL code is correct only if all the components
are correct compared with ground truth. The Exact Matching metric is the ratio of correct prediction
among all the predictions.

Default Instruction: The default instruction for this task is as follows:
[TEXT:src]; structured knowledge: "[STRUCT:database,preprocessor=database_to_text]
,→ ". generating sql code. -> [TEXT:tgt]


Similar with [109], we consider the task as a sequence to sequence language task. src slot is the
question text, and the database slot is the corresponding text format database information of the
samples. The database information is transformed by table_to_text into
| [database name] | [table_1 name] : [column_1 name] ( [mentioned row names] ), [
column_2 name], [column_3 name], ... [table_2 name] : ...


The mentioned row names are the rows which are mentioned in the question. Adding the
mentioned row names improves the performance in most cases [109].

C.5.2    Table-to-Text (DART)
Task Introduction: Table-to-Text [15, 52] aims to describe a table by natural language. We conduct
experiments on DART [66], which is a triplet component table dataset. We consider the triplets as a
three-column, multi-row table without column names. DART has 62 659, 5980, and 12 552 examples
for training, validation, and testing, respectively. The evaluation metric of Table-to-Text is BLEU [69]
from SacreBLEU [73].
  6 https://www.data-baker.com/open_source.html




                                                  24

## Page 25

Default Instruction: The default instruction for this task is as follows:
structured knowledge: "[SRTUCT:database,preprocessor=table_to_text]". how to
,→ describe the tripleset? -> [TEXT:tgt]


We consider the task as a sequence-to-sequence language task, where database is the table information
following the format as
 [row1 col1] : [row1 col2] : [row1 col3] | [row2 col1] : [row2 col2] : [row2 col3]
 | ...


C.5.3    TableQA (FeTaQA)
Task Introduction: TableQA [44] is a question answering task according to a given table. We use
FeTaQA dataset [65] to evaluate our methods. FeTaQA is dataset based on 10 k Wikipedia entries
of (table, question, free-form answer, supporting table cells). We only use the table, question and
free-form answers. The evaluation of TableQA is BLEU [69].

Default Instruction: The default instruction for this task is as follows:
structured knowledge: "[STRUCT:database,preprocessor=table_to_text]". what is the
,→ answer of the question "[TEXT:src]"? -> [TEXT:tgt]


The src is the question, the database is the table, and the tgt is the predict answer. The table
format is the same as Table-to-Text.

C.5.4    Sudoku
Task Introduction: Sudoku is a common math puzzle game, which fills the blank of a 9 × 9
tables with digits 1-9, such that each digit appears exactly once in each row, column, and 3 × 3 box.
Normally, a Sudoku has a single unique solution. We use the Sudoku dataset in Kaggle7 , which
contains 10 M puzzles, with difficulty from easy to hard. The dataset is randomly split into 1000
samples for validation and 1000 for testing with the rest used for training. We use Solved Acc as the
evaluation metrics, which means the prediction that meets all the requirements is considered correct.

Default Instruction: The default instruction for this task is as follows:
"[STRUCT:src,preprocessor=sudoku_to_text]". solve the sudoku. -> [STRUCT:tgt,
,→ preprocessor=sudoku_to_text]


The src is the sudoku puzzles. sudoku_to_text uses “:” to split columns and “|” to split rows
into the form like
 0 : 8 : 5 : 2 : 3 : 0 : 0 : 7 : 0 |
 1 : 4 : 0 : 8 : 0 : 9 : 0 : 0 : 0 |
 0 : 7 : 0 : 0 : 1 : 0 : 0 : 0 : 8 |
 7 : 0 : 9 : 0 : 0 : 5 : 0 : 0 : 3 |
 0 : 0 : 0 : 1 : 6 : 0 : 0 : 0 : 0 |
 5 : 0 : 2 : 3 : 0 : 0 : 0 : 1 : 0 |
 0 : 0 : 1 : 7 : 4 : 8 : 0 : 5 : 9 |
 6 : 5 : 0 : 9 : 0 : 3 : 0 : 0 : 0 |
 8 : 9 : 0 : 6 : 0 : 0 : 7 : 0 : 2 |


In the sequence, 0 means blank. The tgt is the same format as src, replacing the 0 with answers.

C.6     Motion-Related Task

C.6.1    Text-to-Motion Synthesis
Task Introduction: The text-to-motion synthesis task requires the model to generate a clip of
human motion meeting the description of the given text. We use the text-motion pairs provided
  7 https://www.kaggle.com/datasets/rohanrao/sudoku




                                                 25

## Page 26

Specialist          Generalist & Generalist MoE
    Task               Dataset
                                               Batch Size           LR                 Batch Size
    Text only tasks
    Instruction Tuning NaturalInstruction v2    512                 1 × 10−5             512
    Summarization      Gigaword                 512                 1 × 10−4             512
    Image tasks
    Classification    ILSVRC                    256                 5 × 10−5           2048
    Visual Entailment SNLI-VE                   256                 2 × 10−5            256
    Captioning        COCO                      128                 1 × 10−5           2048
    Visual Grounding RefCOCO                    128                 3 × 10−5           2048
    Grounded Caption RefCOCO                    256                 1 × 10−5            256
    VQA               VQA v2                    512                 5 × 10−5           1536
    Image Generation COCO                       512                 1 × 10−3            512
    Audio tasks
    ASR                LibriSpeech              256                 1 × 10−3           2048
    TTS                LJSpeech                 256                 1 × 10−3           1024
    Video tasks
    Classification     Kinetics400              512                 5 × 10−5             512
    Captioning         MSR-VTT                  256                 5 × 10−5             128
    VQA                MSR-VTT QA               512                 5 × 10−5             256
    Motion tasks
    Text-to-Motion     AMASS/KIT/AIST++         512                 1 × 10−3           2048
    Other tasks
    Table-to-Text      DART                     192                 5 × 10−5             128
    Text-to-SQL        Spider                    64                 5 × 10−5             256

Table 4: Tasks, datasets, and main optimization hyper-parameters used in the experiments. We list
the configurations of single-task and multi-task settings.


by KIT [72]. The AMASS [62] dataset is also used to enrich the training data. The text is set to
an empty string when using AMASS, since AMASS does not provide text labels. Unlike previous
works [2, 57], we learn the rotation parameters rather than the positions of all the joints, in order
to produce visually better results, which unfortunately means that we cannot directly compare our
approach to the previous methods on the same benchmark.

Default Instruction: The default instruction for the text-to-motion task is as follows:
motion capture: [TEXT:title] -> [MOTION:bvh_frames]


The training criterion and the inference generator follow the DDPM method. The accompanied
preprocessor, adapter, and postprocessor are also available. Please refer to Appendix B.7 for more
details.

D      More Experimental Settings
The task mixture used in multi-task training include:
       1. Text summarization on Gigaword [85]
       2. Instruction tuning on Natural-Instructions v2 [99]
       3. Image classification on ImageNet-1K [86]
       4. Image captioning on COCO Caption [20]
       5. Visual entailment on SNLI-VE [108]
       6. Visual grounding on RefCOCO [112]
       7. Grounded image captioning on RefCOCO [112]
       8. Image generation on COCO Caption [20]
       9. Visual question answering on VQA v2 [35]


                                                      26

## Page 27

10. Video classification on Kinetics400 [86]
    11. Video captioning on MSR-VTT [111]
    12. Video question answering on MSR-VTT QA [110]
    13. Automatic speech recognition on LibriSpeech [68]
    14. Text-to-speech on LJSpeech [42]
    15. Table-to-text on DART [66]
    16. Text-to-SQL on Spider [113]
    17. Text-to-motion synthesis on AMASS [62], KIT [72] and AIST++ [55]

2 of these tasks, i.e., grounded image captioning and text-to-motion synthesis, does not come with
validation sets and as a result, no scores are reported.
The optimization settings for those tasks are listed in Tab. 4. For multi-task learning, as shown in
Sec. 5, a learning rate of 3 × 10−4 is used. The batch size is altered to better suit the multi-task
learning settings. For single-task learning, each specialist is trained with a more appropriate set of
hyper-parameters.

References
  [1] Martín Abadi, Paul Barham, Jianmin Chen, Zhifeng Chen, Andy Davis, Jeffrey Dean, Matthieu Devin,
      Sanjay Ghemawat, Geoffrey Irving, Michael Isard, Manjunath Kudlur, Josh Levenberg, Rajat Monga,
      Sherry Moore, Derek Gordon Murray, Benoit Steiner, Paul A. Tucker, Vijay Vasudevan, Pete Warden,
      Martin Wicke, Yuan Yu, and Xiaoqiang Zheng. Tensorflow: A system for large-scale machine learning.
      In OSDI, pages 265–283, 2016. 2
  [2] Chaitanya Ahuja and Louis-Philippe Morency. Language2pose: Natural language grounded pose fore-
      casting. In 3DV, 2019. 26
  [3] Jean-Baptiste Alayrac, Jeff Donahue, Pauline Luc, Antoine Miech, Iain Barr, Yana Hasson, Karel Lenc,
      Arthur Mensch, Katie Millican, Malcolm Reynolds, Roman Ring, Eliza Rutherford, Serkan Cabi, Tengda
      Han, Zhitao Gong, Sina Samangooei, Marianne Monteiro, Jacob Menick, Sebastian Borgeaud, Andrew
      Brock, Aida Nematzadeh, Sahand Sharifzadeh, Mikolaj Binkowski, Ricardo Barreira, Oriol Vinyals,
      Andrew Zisserman, and Karen Simonyan. Flamingo: a visual language model for few-shot learning.
      CoRR, abs/2204.14198, 2022. 1, 2, 6
  [4] Jean-Baptiste Alayrac, Jeff Donahue, Pauline Luc, Antoine Miech, Iain Barr, Yana Hasson, Karel Lenc,
      Arthur Mensch, Katie Millican, Malcolm Reynolds, et al. Flamingo: a visual language model for few-shot
      learning. arXiv preprint arXiv:2204.14198, 2022. 6, 9
  [5] Peter Anderson, Xiaodong He, Chris Buehler, Damien Teney, Mark Johnson, Stephen Gould, and Lei
      Zhang. Bottom-up and top-down attention for image captioning and visual question answering. 2018
      IEEE/CVF Conference on Computer Vision and Pattern Recognition, pages 6077–6086, 2018. 21
  [6] Stanislaw Antol, Aishwarya Agrawal, Jiasen Lu, Margaret Mitchell, Dhruv Batra, C Lawrence Zitnick,
      and Devi Parikh. Vqa: Visual question answering. In ICCV, pages 2425–2433, 2015. 21
  [7] Junyi Ao, Rui Wang, Long Zhou, Chengyi Wang, Shuo Ren, Yu Wu, Shujie Liu, Tom Ko, Qing Li,
      Yu Zhang, Zhihua Wei, Yao Qian, Jinyu Li, and Furu Wei. Speecht5: Unified-modal encoder-decoder
      pre-training for spoken language processing. In ACL (1), pages 5723–5738, 2022. 9
  [8] Hangbo Bao, Li Dong, Songhao Piao, and Furu Wei. BEiT: BERT pre-training of image transformers. In
      ICLR, 2022. 20, 22
  [9] Roy Bar-Haim, Ido Dagan, Bill Dolan, Lisa Ferro, Danilo Giampiccolo, Bernardo Magnini, and Idan
      Szpektor. The second pascal recognising textual entailment challenge, 2006. 18
 [10] Paul Barham, Aakanksha Chowdhery, Jeff Dean, Sanjay Ghemawat, Steven Hand, Dan Hurt, Michael
      Isard, Hyeontaek Lim, Ruoming Pang, Sudip Roy, Brennan Saeta, Parker Schuh, Ryan Sepassi, Laurent El
      Shafey, Chandramohan A. Thekkath, and Yonghui Wu. Pathways: Asynchronous distributed dataflow for
      ML. In MLSys, 2022. 10
 [11] Luisa Bentivogli, Bernardo Magnini, Ido Dagan, Hoa Trang Dang, and Danilo Giampiccolo. The fifth
      PASCAL recognizing textual entailment challenge. In TAC, 2009. 18
 [12] Samuel R. Bowman, Gabor Angeli, Christopher Potts, and Christopher D. Manning. A large annotated
      corpus for learning natural language inference. In EMNLP, pages 632–642, 2015. 18
 [13] Tom B. Brown, Benjamin Mann, Nick Ryder, Melanie Subbiah, Jared Kaplan, Prafulla Dhariwal, Arvind
      Neelakantan, Pranav Shyam, Girish Sastry, Amanda Askell, Sandhini Agarwal, Ariel Herbert-Voss,
      Gretchen Krueger, Tom Henighan, Rewon Child, Aditya Ramesh, Daniel M. Ziegler, Jeffrey Wu, Clemens
      Winter, Christopher Hesse, Mark Chen, Eric Sigler, Mateusz Litwin, Scott Gray, Benjamin Chess, Jack
      Clark, Christopher Berner, Sam McCandlish, Alec Radford, Ilya Sutskever, and Dario Amodei. Language
      models are few-shot learners. In NeurIPS, 2020. 1, 2, 9
 [14] Hui Bu, Jiayu Du, Xingyu Na, Bengu Wu, and Hao Zheng. AISHELL-1: An open-source mandarin
      speech corpus and a speech recognition baseline. In O-COCOSDA, pages 1–5, 2017. 23
 [15] Alison Cawsey, Bonnie L. Webber, and Ray B. Jones. Brief review: Natural language generation in health
      care. J. Am. Medical Informatics Assoc., 4(6):473–482, 1997. 24


                                                    27

## Page 28

[16] Daniel M. Cer, Mona T. Diab, Eneko Agirre, Iñigo Lopez-Gazpio, and Lucia Specia. Semeval-2017 task
     1: Semantic textual similarity multilingual and crosslingual focused evaluation. In SemEval@ACL, pages
     1–14, 2017. 18
[17] Kai Chen, Jiaqi Wang, Jiangmiao Pang, Yuhang Cao, Yu Xiong, Xiaoxiao Li, Shuyang Sun, Wansen Feng,
     Ziwei Liu, Jiarui Xu, Zheng Zhang, Dazhi Cheng, Chenchen Zhu, Tianheng Cheng, Qijie Zhao, Buyu Li,
     Xin Lu, Rui Zhu, Yue Wu, Jifeng Dai, Jingdong Wang, Jianping Shi, Wanli Ouyang, Chen Change Loy,
     and Dahua Lin. MMDetection: Open MMLab detection toolbox and benchmark. CoRR, abs/1906.07155,
     2019. 2, 5
[18] Ting Chen, Saurabh Saxena, Lala Li, David J. Fleet, and Geoffrey E. Hinton. Pix2seq: A language
     modeling framework for object detection. In ICLR, 2022. 17
[19] Ting Chen, Saurabh Saxena, Lala Li, Tsung-Yi Lin, David J. Fleet, and Geoffrey E. Hinton. A unified
     sequence interface for vision tasks. CoRR, abs/2206.07669, 2022. 2
[20] Xinlei Chen, Hao Fang, Tsung-Yi Lin, Ramakrishna Vedantam, Saurabh Gupta, Piotr Dollár, and
     C. Lawrence Zitnick. Microsoft COCO captions: Data collection and evaluation server. CoRR,
     abs/1504.00325, 2015. 12, 21, 22, 26
[21] Aakanksha Chowdhery, Sharan Narang, Jacob Devlin, Maarten Bosma, Gaurav Mishra, Adam Roberts,
     Paul Barham, Hyung Won Chung, Charles Sutton, Sebastian Gehrmann, Parker Schuh, Kensen Shi, Sasha
     Tsvyashchenko, Joshua Maynez, Abhishek Rao, Parker Barnes, Yi Tay, Noam Shazeer, Vinodkumar
     Prabhakaran, Emily Reif, Nan Du, Ben Hutchinson, Reiner Pope, James Bradbury, Jacob Austin, Michael
     Isard, Guy Gur-Ari, Pengcheng Yin, Toju Duke, Anselm Levskaya, Sanjay Ghemawat, Sunipa Dev,
     Henryk Michalewski, Xavier Garcia, Vedant Misra, Kevin Robinson, Liam Fedus, Denny Zhou, Daphne
     Ippolito, David Luan, Hyeontaek Lim, Barret Zoph, Alexander Spiridonov, Ryan Sepassi, David Dohan,
     Shivani Agrawal, Mark Omernick, Andrew M. Dai, Thanumalayan Sankaranarayana Pillai, Marie Pellat,
     Aitor Lewkowycz, Erica Moreira, Rewon Child, Oleksandr Polozov, Katherine Lee, Zongwei Zhou,
     Xuezhi Wang, Brennan Saeta, Mark Diaz, Orhan Firat, Michele Catasta, Jason Wei, Kathy Meier-
     Hellstern, Douglas Eck, Jeff Dean, Slav Petrov, and Noah Fiedel. Palm: Scaling language modeling with
     pathways. CoRR, abs/2204.02311, 2022. 1, 2, 9
[22] Ekin Dogus Cubuk, Barret Zoph, Jonathon Shlens, and Quoc Le. Randaugment: Practical automated data
     augmentation with a reduced search space. In NeurIPS, 2020. 20
[23] Ido Dagan, Oren Glickman, and Bernardo Magnini. The PASCAL recognising textual entailment
     challenge. In MLCW, volume 3944 of Lecture Notes in Computer Science, pages 177–190, 2005. 18
[24] Matthias De Lange, Rahaf Aljundi, Marc Masana, Sarah Parisot, Xu Jia, Aleš Leonardis, Gregory
     Slabaugh, and Tinne Tuytelaars. A continual learning survey: Defying forgetting in classification tasks.
     IEEE transactions on pattern analysis and machine intelligence, 44(7):3366–3385, 2021. 10
[25] Dorottya Demszky, Kelvin Guu, and Percy Liang. Transforming question answering datasets into natural
     language inference datasets. CoRR, abs/1809.02922, 2018. 18
[26] Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. BERT: Pre-training of deep
     bidirectional transformers for language understanding. In NAACL-HLT (1), pages 4171–4186, 2019. 18
[27] Ming Ding, Zhuoyi Yang, Wenyi Hong, Wendi Zheng, Chang Zhou, Da Yin, Junyang Lin, Xu Zou, Zhou
     Shao, Hongxia Yang, and Jie Tang. Cogview: Mastering text-to-image generation via transformers. In
     NeurIPS, pages 19822–19835, 2021. 22
[28] William B. Dolan and Chris Brockett. Automatically constructing a corpus of sentential paraphrases. In
     IWP@IJCNLP, 2005. 18
[29] Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov, Dirk Weissenborn, Xiaohua Zhai, Thomas
     Unterthiner, Mostafa Dehghani, Matthias Minderer, Georg Heigold, Sylvain Gelly, Jakob Uszkoreit, and
     Neil Houlsby. An image is worth 16x16 words: Transformers for image recognition at scale. In ICLR,
     2021. 17
[30] Ramez Elmasri and Shamkant B. Navathe. Fundamentals of Database Systems, 3rd Edition. Addison-
     Wesley-Longman, 2000. 7
[31] Patrick Esser, Robin Rombach, and Björn Ommer. Taming transformers for high-resolution image
     synthesis. In CVPR, pages 12873–12883, 2021. 9, 17, 22
[32] Haoqi Fan, Yanghao Li, Bo Xiong, Wan-Yen Lo, and Christoph Feichtenhofer. Pyslowfast, 2020. 17
[33] Haoqi Fan, Bo Xiong, Karttikeya Mangalam, Yanghao Li, Zhicheng Yan, Jitendra Malik, and Christoph
     Feichtenhofer. Multiscale vision transformers. In ICCV, pages 6804–6815, 2021. 17, 23
[34] Danilo Giampiccolo, Bernardo Magnini, Ido Dagan, and Bill Dolan. The third PASCAL recognizing
     textual entailment challenge. In ACL-PASCAL@ACL, pages 1–9, 2007. 18
[35] Yash Goyal, Tejas Khot, Douglas Summers-Stay, Dhruv Batra, and Devi Parikh. Making the V in
     VQA matter: Elevating the role of image understanding in visual question answering. In CVPR, pages
     6325–6334, 2017. 12, 21, 26
[36] Alex Graves, Santiago Fernández, Faustino J. Gomez, and Jürgen Schmidhuber. Connectionist temporal
     classification: labelling unsegmented sequence data with recurrent neural networks. In ICML, volume
     148 of ACM International Conference Proceeding Series, pages 369–376, 2006. 9
[37] Kaiming He, Xinlei Chen, Saining Xie, Yanghao Li, Piotr Dollár, and Ross B. Girshick. Masked
     autoencoders are scalable vision learners. In CVPR, pages 15979–15988, 2022. 22
[38] Kaiming He, Xiangyu Zhang, Shaoqing Ren, and Jian Sun. Deep residual learning for image recognition.
     In CVPR, pages 770–778, 2016. 17



                                                    28

## Page 29

[39] Jonathan Ho, Ajay Jain, and Pieter Abbeel. Denoising diffusion probabilistic models. In NeurIPS, 2020.
     9, 18
[40] Yupan Huang, Hongwei Xue, Bei Liu, and Yutong Lu. Unifying multimodal transformer for bi-directional
     image and text generation. In ACM Multimedia, pages 1138–1147, 2021. 22
[41] Loshchilov Ilya and Hutter Frank. Decoupled weight decay regularization. In ICLR, 2019. 10, 15
[42] Keith Ito and Linda Johnson. The LJ speech dataset, 2017. Dataset available at keithito.com/LJ-Speech-
     Dataset/. 12, 24, 27
[43] Shankar Iyer, Nikhil Dandekar, and Kornél Csernai. First quora dataset release: Question pairs, 2017. 18
[44] Nengzheng Jin, Joanna Siebert, Dongfang Li, and Qingcai Chen. A survey on table question answering:
     Recent advances. CoRR, abs/2207.05270, 2022. 25
[45] Andrej Karpathy and Li Fei-Fei. Deep visual-semantic alignments for generating image descriptions. In
     CVPR, pages 3128–3137, 2015. 21
[46] Will Kay, João Carreira, Karen Simonyan, Brian Zhang, Chloe Hillier, Sudheendra Vijayanarasimhan,
     Fabio Viola, Tim Green, Trevor Back, Paul Natsev, Mustafa Suleyman, and Andrew Zisserman. The
     kinetics human action video dataset. CoRR, abs/1705.06950, 2017. 23
[47] Sahar Kazemzadeh, Vicente Ordonez, Mark Matten, and Tamara L. Berg. ReferItGame: Referring to
     objects in photographs of natural scenes. In EMNLP, pages 787–798, 2014. 12, 21
[48] Tom Ko, Vijayaditya Peddinti, Daniel Povey, Michael L. Seltzer, and Sanjeev Khudanpur. A study on
     data augmentation of reverberant speech for robust speech recognition. In ICASSP, pages 5220–5224,
     2017. 17
[49] Jungil Kong, Jaehyeon Kim, and Jaekyoung Bae. HiFi-GAN: Generative adversarial networks for efficient
     and high fidelity speech synthesis. In NeurIPS, 2020. 17, 24
[50] Ranjay Krishna, Yuke Zhu, Oliver Groth, Justin Johnson, Kenji Hata, Joshua Kravitz, Stephanie Chen,
     Yannis Kalantidis, Li-Jia Li, David A. Shamma, Michael S. Bernstein, and Li Fei-Fei. Visual genome:
     Connecting language and vision using crowdsourced dense image annotations. Int. J. Comput. Vis.,
     123(1):32–73, 2017. 21, 22
[51] Alina Kuznetsova, Hassan Rom, Neil Alldrin, Jasper R. R. Uijlings, Ivan Krasin, Jordi Pont-Tuset, Shahab
     Kamali, Stefan Popov, Matteo Malloci, Alexander Kolesnikov, Tom Duerig, and Vittorio Ferrari. The
     open images dataset V4. Int. J. Comput. Vis., 128(7):1956–1981, 2020. 22
[52] Rémi Lebret, David Grangier, and Michael Auli. Neural text generation from structured data with
     application to the biography domain. In EMNLP, pages 1203–1213, 2016. 24
[53] Hector J. Levesque. The winograd schema challenge. In AAAI Spring Symposium: Logical Formalizations
     of Commonsense Reasoning, 2011. 18
[54] Mike Lewis, Yinhan Liu, Naman Goyal, Marjan Ghazvininejad, Abdelrahman Mohamed, Omer Levy,
     Veselin Stoyanov, and Luke Zettlemoyer. BART: Denoising sequence-to-sequence pre-training for natural
     language generation, translation, and comprehension. In ACL, pages 7871–7880, 2020. 20
[55] Ruilong Li, Shan Yang, David A. Ross, and Angjoo Kanazawa. AI choreographer: Music conditioned 3d
     dance generation with aist++. In ICCV, 2021. 27
[56] Xiang Lisa Li and Percy Liang. Prefix-tuning: Optimizing continuous prompts for generation. In
     ACL/IJCNLP (1), pages 4582–4597, 2021. 6
[57] Angela S. Lin, Lemeng Wu, Rodolfo Corona, Kevin Tai, Qixing Huang, and Raymond J. Mooney.
     Generating animated videos of human activities from natural language descriptions. In ViGIL@NeurIPS,
     2018. 26
[58] Chin-Yew Lin. Rouge: A package for automatic evaluation of summaries. In ACL 2004, pages 74–81,
     2004. 12, 19, 20
[59] Kevin Lin, Linjie Li, Chung-Ching Lin, Faisal Ahmed, Zhe Gan, Zicheng Liu, Yumao Lu, and Lijuan
     Wang. SwinBERT: End-to-end transformers with sparse attention for video captioning. In CVPR, pages
     17928–17937, 2022. 23
[60] Yinhan Liu, Myle Ott, Naman Goyal, Jingfei Du, Mandar Joshi, Danqi Chen, Omer Levy, Mike Lewis,
     Luke Zettlemoyer, and Veselin Stoyanov. RoBERTa: A robustly optimized BERT pretraining approach.
     CoRR, abs/1907.11692, 2019. 15
[61] Jiasen Lu, Christopher Clark, Rowan Zellers, Roozbeh Mottaghi, and Aniruddha Kembhavi. Unified-io:
     A unified model for vision, language, and multi-modal tasks. CoRR, abs/2206.08916, 2022. 1, 2, 6, 11, 12
[62] Naureen Mahmood, Nima Ghorbani, Nikolaus F. Troje, Gerard Pons-Moll, and Michael J. Black. AMASS:
     Archive of motion capture as surface shapes. In ICCV, 2019. 26, 27
[63] Brian W. Matthews. Comparison of the predicted and observed secondary structure of t4 phage lysozyme.
     Biochimica et Biophysica Acta (BBA) - Protein Structure, 405(2):442–451, 1975. 18
[64] Marvin Minsky. Society of mind. Simon and Schuster, 1988. 1
[65] Linyong Nan, Chiachun Hsieh, Ziming Mao, Xi Victoria Lin, Neha Verma, Rui Zhang, Wojciech
     Kryscinski, Hailey Schoelkopf, Riley Kong, Xiangru Tang, Mutethia Mutuma, Ben Rosand, Isabel
     Trindade, Renusree Bandaru, Jacob Cunningham, Caiming Xiong, and Dragomir R. Radev. FeTaQA:
     Free-form table question answering. Trans. Assoc. Comput. Linguistics, 10:35–49, 2022. 25
[66] Linyong Nan, Dragomir R. Radev, Rui Zhang, Amrit Rau, Abhinand Sivaprasad, Chiachun Hsieh, Xiangru
     Tang, Aadit Vyas, Neha Verma, Pranav Krishna, Yangxiaokang Liu, Nadia Irwanto, Jessica Pan, Faiaz
     Rahman, Ahmad Zaidi, Mutethia Mutuma, Yasin Tarabar, Ankit Gupta, Tao Yu, Yi Chern Tan, Xi Victoria
     Lin, Caiming Xiong, Richard Socher, and Nazneen Fatema Rajani. DART: Open-domain structured data
     record to text generation. In NAACL-HLT, pages 432–447, 2021. 12, 24, 27



                                                    29

## Page 30

[67] Myle Ott, Sergey Edunov, Alexei Baevski, Angela Fan, Sam Gross, Nathan Ng, David Grangier, and
     Michael Auli. fairseq: A fast, extensible toolkit for sequence modeling. In NAACL-HLT (Demonstrations),
     pages 48–53. Association for Computational Linguistics, 2019. 6
[68] Vassil Panayotov, Guoguo Chen, Daniel Povey, and Sanjeev Khudanpur. Librispeech: An ASR corpus
     based on public domain audio books. In ICASSP, pages 5206–5210, 2015. 12, 23, 27
[69] Kishore Papineni, Salim Roukos, Todd Ward, and Wei-Jing Zhu. Bleu: a method for automatic evaluation
     of machine translation. In ACL, pages 311–318, 2002. 24, 25
[70] Daniel S. Park, William Chan, Yu Zhang, Chung-Cheng Chiu, Barret Zoph, Ekin D. Cubuk, and
     Quoc V. Le. Specaugment: A simple data augmentation method for automatic speech recognition. In
     INTERSPEECH, pages 2613–2617, 2019. 17
[71] Adam Paszke, Sam Gross, Francisco Massa, Adam Lerer, James Bradbury, Gregory Chanan, Trevor
     Killeen, Zeming Lin, Natalia Gimelshein, Luca Antiga, Alban Desmaison, Andreas Köpf, Edward Z.
     Yang, Zachary DeVito, Martin Raison, Alykhan Tejani, Sasank Chilamkurthy, Benoit Steiner, Lu Fang,
     Junjie Bai, and Soumith Chintala. PyTorch: An imperative style, high-performance deep learning library.
     In NeurIPS, pages 8024–8035, 2019. 2
[72] Matthias Plappert, Christian Mandery, and Tamim Asfour. The KIT motion-language dataset. Big Data,
     4(4):236–252, dec 2016. 26, 27
[73] Matt Post. A call for clarity in reporting BLEU scores. In WMT, pages 186–191, 2018. 24
[74] N. Vishnu Prasad and Srinivasan Umesh. Improved cepstral mean and variance normalization using
     bayesian framework. In ASRU, pages 156–161, 2013. 17
[75] Alec Radford, Jong Wook Kim, Chris Hallacy, Aditya Ramesh, Gabriel Goh, Sandhini Agarwal, Girish
     Sastry, Amanda Askell, Pamela Mishkin, Jack Clark, Gretchen Krueger, and Ilya Sutskever. Learning
     transferable visual models from natural language supervision. In ICML, volume 139 of Proceedings of
     Machine Learning Research, pages 8748–8763, 2021. 2, 6
[76] Alec Radford, Karthik Narasimhan, Tim Salimans, and Ilya Sutskever. Improving language understanding
     by generative pre-training. Technical report, OpenAI, 2018. 2
[77] Alec Radford, Jeffrey Wu, Rewon Child, David Luan, Dario Amodei, and Ilya Sutskever. Language
     models are unsupervised multitask learners. Technical report, OpenAI, 2019. 2, 17
[78] Colin Raffel, Noam Shazeer, Adam Roberts, Katherine Lee, Sharan Narang, Michael Matena, Yanqi Zhou,
     Wei Li, and Peter J. Liu. Exploring the limits of transfer learning with a unified text-to-text transformer. J.
     Mach. Learn. Res., 21:140:1–140:67, 2020. 1, 8, 9
[79] Pranav Rajpurkar, Jian Zhang, Konstantin Lopyrev, and Percy Liang. Squad: 100, 000+ questions for
     machine comprehension of text. In EMNLP, pages 2383–2392, 2016. 18
[80] Aditya Ramesh, Mikhail Pavlov, Gabriel Goh, Scott Gray, Chelsea Voss, Alec Radford, Mark Chen, and
     Ilya Sutskever. Zero-shot text-to-image generation. In ICML, volume 139 of Proceedings of Machine
     Learning Research, pages 8821–8831, 2021. 22
[81] Scott Reed, Konrad Zolna, Emilio Parisotto, Sergio Gómez Colmenarejo, Alexander Novikov, Gabriel
     Barth-maron, Mai Giménez, Yury Sulsky, Jackie Kay, Jost Tobias Springenberg, Tom Eccles, Jake Bruce,
     Ali Razavi, Ashley Edwards, Nicolas Heess, Yutian Chen, Raia Hadsell, Oriol Vinyals, Mahyar Bordbar,
     and Nando de Freitas. A generalist agent. Trans. Mach. Learn. Res., 2022. Featured Certification. 1, 2
[82] Scott E. Reed, Konrad Zolna, Emilio Parisotto, Sergio Gomez Colmenarejo, Alexander Novikov, Gabriel
     Barth-Maron, Mai Gimenez, Yury Sulsky, Jackie Kay, Jost Tobias Springenberg, Tom Eccles, Jake Bruce,
     Ali Razavi, Ashley Edwards, Nicolas Heess, Yutian Chen, Raia Hadsell, Oriol Vinyals, Mahyar Bordbar,
     and Nando de Freitas. A generalist agent. CoRR, abs/2205.06175, 2022. 6, 9
[83] Robin Rombach, Andreas Blattmann, Dominik Lorenz, Patrick Esser, and Björn Ommer. High-resolution
     image synthesis with latent diffusion models, 2021. 22
[84] Olaf Ronneberger, Philipp Fischer, and Thomas Brox. U-net: Convolutional networks for biomedical
     image segmentation. In Nassir Navab, Joachim Hornegger, William M. Wells III, and Alejandro F.
     Frangi, editors, Medical Image Computing and Computer-Assisted Intervention - MICCAI 2015 - 18th
     International Conference Munich, Germany, October 5 - 9, 2015, Proceedings, Part III, volume 9351 of
     Lecture Notes in Computer Science, pages 234–241. Springer, 2015. 9
[85] Alexander M. Rush, Sumit Chopra, and Jason Weston. A neural attention model for abstractive sentence
     summarization. In EMNLP, pages 379–389, 2015. 12, 19, 26
[86] Olga Russakovsky, Jia Deng, Hao Su, Jonathan Krause, Sanjeev Satheesh, Sean Ma, Zhiheng Huang,
     Andrej Karpathy, Aditya Khosla, Michael S. Bernstein, Alexander C. Berg, and Li Fei-Fei. Imagenet
     large scale visual recognition challenge. Int. J. Comput. Vis., 115(3):211–252, 2015. 12, 20, 26, 27
[87] Victor Sanh, Albert Webson, Colin Raffel, Stephen Bach, Lintang Sutawika, Zaid Alyafeai, Antoine Chaf-
     fin, Arnaud Stiegler, Arun Raja, Manan Dey, M Saiful Bari, Canwen Xu, Urmish Thakker, Shanya Sharma
     Sharma, Eliza Szczechla, Taewoon Kim, Gunjan Chhablani, Nihal V. Nayak, Debajyoti Datta, Jonathan
     Chang, Mike Tian-Jian Jiang, Han Wang, Matteo Manica, Sheng Shen, Zheng Xin Yong, Harshit Pandey,
     Rachel Bawden, Thomas Wang, Trishala Neeraj, Jos Rozen, Abheesht Sharma, Andrea Santilli, Thibault
     Févry, Jason Alan Fries, Ryan Teehan, Teven Le Scao, Stella Biderman, Leo Gao, Thomas Wolf, and
     Alexander M. Rush. Multitask prompted training enables zero-shot task generalization. In ICLR, 2022. 2,
     6
[88] Shuai Shao, Zeming Li, Tianyuan Zhang, Chao Peng, Gang Yu, Xiangyu Zhang, Jing Li, and Jian Sun.
     Objects365: A large-scale, high-quality dataset for object detection. In ICCV, pages 8429–8438, 2019. 22



                                                       30

## Page 31

[89] Jonathan Shen, Ruoming Pang, Ron J. Weiss, Mike Schuster, Navdeep Jaitly, Zongheng Yang, Zhifeng
      Chen, Yu Zhang, Yuxuan Wang, RJ-Skerrv Ryan, Rif A. Saurous, Yannis Agiomyrgiannakis, and Yonghui
      Wu. Natural TTS synthesis by conditioning wavenet on MEL spectrogram predictions. In ICASSP, pages
      4779–4783, 2018. 17
 [90] Richard Socher, Alex Perelygin, Jean Wu, Jason Chuang, Christopher D. Manning, Andrew Y. Ng, and
      Christopher Potts. Recursive deep models for semantic compositionality over a sentiment treebank. In
      EMNLP, pages 1631–1642, 2013. 18
 [91] Aarohi Srivastava, Abhinav Rastogi, Abhishek Rao, Abu Awal Md Shoeb, Abubakar Abid, Adam
      Fisch, Adam R. Brown, Adam Santoro, Aditya Gupta, Adrià Garriga-Alonso, Agnieszka Kluska, Aitor
      Lewkowycz, Akshat Agarwal, Alethea Power, Alex Ray, Alex Warstadt, Alexander W. Kocurek, Ali
      Safaya, Ali Tazarv, Alice Xiang, Alicia Parrish, Allen Nie, Aman Hussain, Amanda Askell, Amanda
      Dsouza, Ameet Rahane, Anantharaman S. Iyer, Anders Andreassen, Andrea Santilli, Andreas Stuhlmüller,
      Andrew M. Dai, Andrew La, Andrew K. Lampinen, Andy Zou, Angela Jiang, Angelica Chen, Anh Vuong,
      Animesh Gupta, Anna Gottardi, Antonio Norelli, Anu Venkatesh, Arash Gholamidavoodi, Arfa Tabassum,
      Arul Menezes, Arun Kirubarajan, Asher Mullokandov, Ashish Sabharwal, Austin Herrick, Avia Efrat,
      Aykut Erdem, Ayla Karakas, and et al. Beyond the imitation game: Quantifying and extrapolating the
      capabilities of language models. CoRR, abs/2206.04615, 2022. 1
 [92] Aäron van den Oord, Oriol Vinyals, and Koray Kavukcuoglu. Neural discrete representation learning. In
      NIPS, 2017. 9
 [93] Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Lukasz
      Kaiser, and Illia Polosukhin. Attention is all you need. In NIPS, pages 5998–6008, 2017. 9
 [94] Ramakrishna Vedantam, C. Lawrence Zitnick, and Devi Parikh. CIDEr: Consensus-based image
      description evaluation. In CVPR, pages 4566–4575, 2015. 21, 23
 [95] Alex Wang, Amanpreet Singh, Julian Michael, Felix Hill, Omer Levy, and Samuel R. Bowman. GLUE:
      A multi-task benchmark and analysis platform for natural language understanding. In ICLR (Poster),
      2019. 18
 [96] Peng Wang, An Yang, Rui Men, Junyang Lin, Shuai Bai, Zhikang Li, Jianxin Ma, Chang Zhou, Jingren
      Zhou, and Hongxia Yang. OFA: Unifying architectures, tasks, and modalities through a simple sequence-
      to-sequence learning framework. In ICML, volume 162 of Proceedings of Machine Learning Research,
      pages 23318–23340, 2022. 1, 2, 6, 9, 10, 19, 21, 22
 [97] Wenhui Wang, Hangbo Bao, Li Dong, Johan Bjorck, Zhiliang Peng, Qiang Liu, Kriti Aggarwal,
      Owais Khan Mohammed, Saksham Singhal, Subhojit Som, and Furu Wei. Image as a foreign lan-
      guage: Beit pretraining for all vision and vision-language tasks. CoRR, abs/2208.10442, 2022. 2,
      9
 [98] Wenhui Wang, Hangbo Bao, Li Dong, and Furu Wei. Vlmo: Unified vision-language pre-training with
      mixture-of-modality-experts. CoRR, abs/2111.02358, 2021. 9, 10
 [99] Yizhong Wang, Swaroop Mishra, Pegah Alipoormolabashi, Yeganeh Kordi, Amirreza Mirzaei, Anjana
      Arunkumar, Arjun Ashok, Arut Selvan Dhanasekaran, Atharva Naik, David Stap, Eshaan Pathak, Giannis
      Karamanolakis, Haizhi Gary Lai, Ishan Purohit, Ishani Mondal, Jacob Anderson, Kirby Kuznia, Krima
      Doshi, Maitreya Patel, Kuntal Kumar Pal, Mehrad Moradshahi, Mihir Parmar, Mirali Purohit, Neeraj
      Varshney, Phani Rohitha Kaza, Pulkit Verma, Ravsehaj Singh Puri, Rushang Karia, Shailaja Keyur
      Sampat, Savan Doshi, Siddhartha Mishra, Sujan Reddy, Sumanta Patro, Tanay Dixit, Xudong Shen,
      Chitta Baral, Yejin Choi, Hannaneh Hajishirzi, Noah A. Smith, and Daniel Khashabi. Benchmarking
      generalization via in-context instructions on 1,600+ language tasks. CoRR, abs/2204.07705, 2022. 6, 12,
      20, 26
[100] Alex Warstadt, Amanpreet Singh, and Samuel R. Bowman. Neural network acceptability judgments.
      Trans. Assoc. Comput. Linguistics, 7:625–641, 2019. 18
[101] Shinji Watanabe, Takaaki Hori, Suyoun Kim, John R. Hershey, and Tomoki Hayashi. Hybrid ctc/attention
      architecture for end-to-end speech recognition. IEEE J. Sel. Top. Signal Process., 11(8):1240–1253, 2017.
      23
[102] Jason Wei, Maarten Bosma, Vincent Y Zhao, Kelvin Guu, Adams Wei Yu, Brian Lester, Nan Du,
      Andrew M Dai, and Quoc V Le. Finetuned language models are zero-shot learners. arXiv preprint
      arXiv:2109.01652, 2021. 6, 9
[103] Jason Wei, Maarten Bosma, Vincent Y. Zhao, Kelvin Guu, Adams Wei Yu, Brian Lester, Nan Du,
      Andrew M. Dai, and Quoc V. Le. Finetuned language models are zero-shot learners. In ICLR, 2022. 2
[104] Aaron Steven White, Pushpendre Rastogi, Kevin Duh, and Benjamin Van Durme. Inference is everything:
      Recasting semantic resources into a unified evaluation framework. In IJCNLP(1), pages 996–1005, 2017.
      18
[105] Adina Williams, Nikita Nangia, and Samuel R. Bowman. A broad-coverage challenge corpus for sentence
      understanding through inference. In NAACL-HLT, pages 1112–1122, 2018. 6, 18
[106] Thomas Wolf, Lysandre Debut, Victor Sanh, Julien Chaumond, Clement Delangue, Anthony Moi, Pierric
      Cistac, Tim Rault, Rémi Louf, Morgan Funtowicz, Joe Davison, Sam Shleifer, Patrick von Platen, Clara
      Ma, Yacine Jernite, Julien Plu, Canwen Xu, Teven Le Scao, Sylvain Gugger, Mariama Drame, Quentin
      Lhoest, and Alexander M. Rush. Transformers: State-of-the-art natural language processing. In EMNLP
      (Demos), pages 38–45, 2020. 2, 5, 6




                                                     31

## Page 32

[107] Chenfei Wu, Jian Liang, Lei Ji, Fan Yang, Yuejian Fang, Daxin Jiang, and Nan Duan. NÜWA: Visual
      synthesis pre-training for neural visual world creation. In ECCV (16), volume 13676 of Lecture Notes in
      Computer Science, pages 720–736, 2022. 22
[108] Ning Xie, Farley Lai, Derek Doran, and Asim Kadav. Visual entailment: A novel task for fine-grained
      image understanding. CoRR, abs/1901.06706, 2019. 12, 21, 26
[109] Tianbao Xie, Chen Henry Wu, Peng Shi, Ruiqi Zhong, Torsten Scholak, Michihiro Yasunaga, Chien-
      Sheng Wu, Ming Zhong, Pengcheng Yin, Sida I. Wang, Victor Zhong, Bailin Wang, Chengzu Li, Connor
      Boyle, Ansong Ni, Ziyu Yao, Dragomir R. Radev, Caiming Xiong, Lingpeng Kong, Rui Zhang, Noah A.
      Smith, Luke Zettlemoyer, and Tao Yu. UnifiedSKG: Unifying and multi-tasking structured knowledge
      grounding with text-to-text language models. CoRR, abs/2201.05966, 2022. 18, 24
[110] Dejing Xu, Zhou Zhao, Jun Xiao, Fei Wu, Hanwang Zhang, Xiangnan He, and Yueting Zhuang. Video
      question answering via gradually refined attention over appearance and motion. In ACM Multimedia,
      pages 1645–1653, 2017. 12, 23, 27
[111] Jun Xu, Tao Mei, Ting Yao, and Yong Rui. MSR-VTT: A large video description dataset for bridging
      video and language. In CVPR, pages 5288–5296, 2016. 12, 23, 27
[112] Licheng Yu, Patrick Poirson, Shan Yang, Alexander C. Berg, and Tamara L. Berg. Modeling context in
      referring expressions. In ECCV (2), volume 9906 of Lecture Notes in Computer Science, pages 69–85,
      2016. 12, 21, 26
[113] Tao Yu, Rui Zhang, Kai Yang, Michihiro Yasunaga, Dongxu Wang, Zifan Li, James Ma, Irene Li,
      Qingning Yao, Shanelle Roman, Zilin Zhang, and Dragomir R. Radev. Spider: A large-scale human-
      labeled dataset for complex and cross-domain semantic parsing and text-to-sql task. In EMNLP, pages
      3911–3921, 2018. 12, 24, 27
[114] Yu Zhang and Qiang Yang. A survey on multi-task learning. IEEE Transactions on Knowledge and Data
      Engineering, 2021. 10
[115] Ruiqi Zhong, Tao Yu, and Dan Klein. Semantic evaluation for text-to-sql with distilled test suites. In
      EMNLP (1), pages 396–411, 2020. 12, 24
[116] Zhun Zhong, Liang Zheng, Guoliang Kang, Shaozi Li, and Yi Yang. Random erasing data augmentation.
      In AAAI, pages 13001–13008, 2020. 20
[117] Yi Zhou, Connelly Barnes, Lu Jingwan, Yang Jimei, and Li Hao. On the continuity of rotation representa-
      tions in neural networks. In CVPR, 2019. 18




                                                    32
