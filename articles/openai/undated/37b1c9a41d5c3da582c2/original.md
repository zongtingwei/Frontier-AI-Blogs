# Generative Pretraining from Pixels

Source: https://cdn.openai.com/papers/Generative_Pretraining_from_Pixels_V1_ICML.pdf

## Page 1

Generative Pretraining from Pixels


      Mark Chen 1 Alec Radford 1 Rewon Child 1 Jeff Wu 1 Heewoo Jun 1 David Luan 1 Ilya Sutskever 1


                         Abstract                                 on the benefits of deep unsupervised representations and re-
                                                                  ported strong results using a single layer of learned features
     Inspired by progress in unsupervised representa-
                                                                  (Coates et al., 2011), or even random features (Huang et al.,
     tion learning for natural language, we examine
                                                                  2014; May et al., 2017). The approach fell out of favor as
     whether similar models can learn useful repre-
                                                                  the state of the art increasingly relied on directly encoding
     sentations for images. We train a sequence Trans-
                                                                  prior structure into the model and utilizing abundant su-
     former to auto-regressively predict pixels, without
                                                                  pervised data to directly learn representations (Krizhevsky
     incorporating knowledge of the 2D input struc-
                                                                  et al., 2012; Graves & Jaitly, 2014). Retrospective study of
     ture. Despite training on low-resolution ImageNet
                                                                  unsupervised pre-training demonstrated that it could even
     without labels, we find that a GPT-2 scale model
                                                                  hurt performance in modern settings (Paine et al., 2014).
     learns strong image representations as measured
     by linear probing, fine-tuning, and low-data clas-           Instead, unsupervised pre-training flourished in a differ-
     sification. On CIFAR-10, we achieve 96.3% ac-                ent domain. After initial strong results for word vectors
     curacy with a linear probe, outperforming a su-              (Mikolov et al., 2013), it has pushed the state of the art
     pervised Wide ResNet, and 99.0% accuracy with                forward in Natural Language Processing on most tasks (Dai
     full fine-tuning, matching the top supervised pre-           & Le, 2015; Peters et al., 2018; Howard & Ruder, 2018;
     trained models. We are also competitive with                 Radford et al., 2018; Devlin et al., 2018). Interestingly, the
     self-supervised benchmarks on ImageNet when                  training objective of a dominant approach like BERT, the
     substituting pixels for a VQVAE encoding, achiev-            prediction of corrupted inputs, closely resembles that of the
     ing 69.0% top-1 accuracy on a linear probe of our            Denoising Autoencoder, which was originally developed for
     features.                                                    images.
                                                                  As a higher dimensional, noisier, and more redundant modal-
                                                                  ity than text, images are believed to be difficult for genera-
1. Introduction                                                   tive modeling. Here, self-supervised approaches designed to
                                                                  encourage the modeling of more global structure (Doersch
Unsupervised pre-training played a central role in the resur-
                                                                  et al., 2015) have shown significant promise. A combination
gence of deep learning. Starting in the mid 2000’s, ap-
                                                                  of new training objectives (Oord et al., 2018), more recent
proaches such as the Deep Belief Network (Hinton et al.,
                                                                  architectures (Gomez et al., 2017), and increased model ca-
2006) and Denoising Autoencoder (Vincent et al., 2008)
                                                                  pacity (Kolesnikov et al., 2019) has allowed these methods
were commonly used in neural networks for computer vi-
                                                                  to achieve state of the art performance in low data settings
sion (Lee et al., 2009) and speech recognition (Mohamed
                                                                  (Hénaff et al., 2019) and sometimes even outperform super-
et al., 2009). It was believed that a model which learned
                                                                  vised representations in transfer learning settings (He et al.,
the data distribution P (X) would also learn beneficial fea-
                                                                  2019; Misra & van der Maaten, 2019).
tures for the subsequent supervised modeling of P (Y |X)
(Lasserre et al., 2006; Erhan et al., 2010). However, advance-    Given that it has been a decade since the original wave of
ments such as piecewise linear activation functions (Nair         generative pre-training methods for images and considering
& Hinton, 2010), improved initializations (Glorot & Ben-          their substantial impact in NLP, this class of methods is due
gio, 2010), and normalization strategies (Ioffe & Szegedy,        for a modern re-examination and comparison with the recent
2015; Ba et al., 2016) removed the need for pre-training in       progress of self-supervised methods. We re-evaluate genera-
order to achieve strong results. Other research cast doubt        tive pre-training on images and demonstrate that when using
  *
                                                                  a flexible architecture (Vaswani et al., 2017), a tractable and
    Equal contribution 1 OpenAI, San Francisco, CA, USA. Corre-   efficient likelihood based training objective (Larochelle &
spondence to: Mark Chen <mark@openai.com>.
                                                                  Murray, 2011; Oord et al., 2016), and significant compute
Proceedings of the 37 th International Conference on Machine      resources (1024 TPU cores), generative pre-training is com-
Learning, Vienna, Austria, PMLR 108, 2020. Copyright 2020 by      petitive with other self-supervised approaches and learns
the author(s).

## Page 2

Generative Pretraining from Pixels




Figure 1. An overview of our approach. First, we pre-process raw images by resizing to a low resolution and reshaping into a 1D sequence.
We then chose one of two pre-training objectives, auto-regressive next pixel prediction or masked pixel prediction. Finally, we evaluate
the representations learned by these objectives with linear probes or fine-tuning.
representations that significantly improve the state of the           for the downstream task rather than because of better pre-
art in low-resolution unsupervised representation learning            training.
settings.
                                                                      We begin this section by defining the auto-regressive and
This is especially promising as our architecture uses a dense         BERT objectives in the context of images. Next, we outline
connectivity pattern which does not encode the 2D spatial             implementation details for our transformer decoder. Finally,
structure of images yet is able to match and even outperform          we describe how the transformer is used for fine-tuning and
approaches which do. We report a set of experiments charac-           how features are extracted for linear probes.
terizing the performance of our approach on many datasets
and in several different evaluation settings (low data, linear        2.1. Pre-training
evaluation, full fine-tuning). We also conduct several exper-         Given an unlabeled dataset X consisting of high dimen-
iments designed to better understand the achieved perfor-             sional data x = (x1 , ..., xn ), we can pick a permutation π
mance of these models. We investigate how representations             of the set [1, n] and model the density p(x) auto-regressively
are computed inside our model via the performance of linear           as follows:
probes as a function of model depth as well as studying how                                 Yn
scaling the resolution and parameter count of the approach                          p(x) =     p(xπi |xπ1 , ..., xπi−1 , θ)
affects performance.                                                                        i=1
                                                                      When working with images, we pick the identity permuta-
2. Approach                                                           tion πi = i for 1 ≤ i ≤ n, also known as raster order. We
                                                                      train our model by minimizing the negative log-likelihood
Our approach consists of a pre-training stage followed by
                                                                      of the data:
a fine-tuning stage. In pre-training, we explore both the
auto-regressive and BERT objectives. We also apply the                                   LAR = E [− log p(x)]
                                                                                                   x∼X
sequence Transformer architecture to predict pixels instead
of language tokens.                                                   We also consider the BERT objective, which samples a
                                                                      sub-sequence M ⊂ [1, n] such that each index i indepen-
One way to measure representation quality is to fine-tune for         dently has probability 0.15 of appearing in M . We call M
image classification. Fine-tuning adds a small classification         the BERT mask, and we train our model by minimizing
head to the model, used to optimize a classification objective        the negative log-likelihood of the “masked” elements xM
and adapts all weights. Pre-training can be viewed as a               conditioned on the “unmasked” ones x[1,n]\M :
favorable initialization or as a regularizer when used in                                      X                         
combination with early stopping (Erhan et al., 2010).                       LBERT = E E              − log p xi |x[1,n]\M
                                                                                          x∼X M
                                                                                                  i∈M
Another approach for measuring representation quality uses
the pre-trained model as a feature extractor. In particular,          In pre-training, we pick one of LAR or LBERT and mini-
given labeled examples (X, Y ), the model is applied to X             mize the loss over our pre-training dataset.
to produce features fX . Then, a linear classifier is trained         2.2. Architecture
on (fX , Y ). Linear probing captures the intuition that good
features should linearly separate the classes of transfer tasks.      The transformer decoder takes an input sequence x1 , ..., xn
Furthermore, linear probes help disentangle feature quality           of discrete tokens and produces a d-dimensional embedding
from model architecture: in fine-tuning, one model may                for each position. The decoder is realized as a stack of
outperform another because its architecture is more suited            L blocks, the l-th of which produces an intermediate em-
                                                                      bedding hl1 , ..., hln also of dimension d. We use the GPT-2

## Page 3

Generative Pretraining from Pixels

(Radford et al., 2019) formulation of the transformer de-         always at the final layer:
coder block, which acts on an input tensor hl as follows:
              nl = layer norm(hl )                                                         f l = hnli ii
              al = hl + multihead attention(nl )
                                                                  where 0 ≤ l ≤ L. We will show in the experiments section
           hl+1 = al + mlp(layer norm(al ))                       that the best features often lie in the middle of the network.
In particular, layer norms precede both the attention and         As in fine-tuning, we project these intermediate features
mlp operations, and all operations lie strictly on residual       to produce class logits. Because we view the features as
paths. We find that such a formulation allows us to scale the     fixed when linear probing, this projection contains the only
transformer with ease.                                            trainable weights, so we can only optimize LCLF .
The only mixing across sequence elements occurs in the            3. Methodology
attention operation, and to ensure proper conditioning when
training the AR objective, we apply the standard upper            Although supervised pre-training is the dominant paradigm
triangular mask to the n×n matrix of attention logits. When       for image classification, curating large labeled image
using the BERT objective, no attention logit masking is           datasets is both expensive and time consuming. Instead
required: after applying content embeddings to the input          of further scaling up labeling efforts, we can instead as-
sequence, we zero out the positions in M .                        pire to learn general purpose representations from the much
                                                                  larger set of available unlabeled images and fine-tune them
Additionally, since we learn independent position embed-
                                                                  for classification. We investigate this setting using Ima-
dings for each sequence element, our BERT model has no
                                                                  geNet as a proxy for a large unlabeled corpus, and small
positional inductive biases (i.e. it is permutation invariant).
                                                                  classic labeled datasets (CIFAR-10, CIFAR-100, STL-10)
Put another way, any spatial relationships between posi-
                                                                  as proxies for downstream tasks.
tions must be learned by the model at train time. This is
not entirely true for the AR model, as choosing the raster        Even in cases where labels are available, unsupervised or
order also fixes a prespecified ordering of the condition-        self-supervised pre-training can still provide benefits in data
als. Nevertheless, permutation invariance is a property in        efficiency or on fine-tuning speed. We investigate this set-
strong contrast to convolutional neural networks, which in-       ting by pre-training on ImageNet without labels and then
corporate the inductive bias that features should arise from      fine-tuning or linear probing with labels.
spatially proximate elements.
                                                                  3.1. Dataset and Data Augmentation
Following the final transformer layer, we apply a layer norm
nL = layer norm(hL ), and learn a projection from nL to           We use the ImageNet ILSVRC 2012 training dataset, split-
logits parameterizing the conditional distributions at each       ting off 4% as our experimental validation set and report
sequence element. When training BERT, we simply ignore            results on the ILSVRC 2012 validation set as our test set.
the logits at unmasked positions.                                 For CIFAR-10, CIFAR-100 and STL-10, we split off 10%
                                                                  of the provided training set instead. We ignore the provided
2.3. Fine-tuning                                                  unlabeled examples in STL-10, which constitute a subset of
                                                                  ImageNet.
When fine-tuning, we average pool nL across the sequence
dimension to extract a d-dimensional vector of features per       When pre-training or fine-tuning on ImageNet, we make use
example:                                                          of lightweight data augmentation. First, we randomly resize
                        f L = hnL
                                i ii                              the image such that the shorter sidelength is in the range
We learn a projection from f L to class logits, which we use      [256, 384]. Next, we take a random 224 × 224 crop. When
to minimize a cross entropy loss LCLF .                           evaluating on ImageNet, we resize the image such that the
                                                                  shorter sidelength is 224, and use the single 224×224 center
While fine-tuning on LCLF yields reasonable downstream            crop.
performance, we find empirically that the joint objective
                                                                  When full-network fine-tuning on CIFAR-10 and CIFAR-
                      LGEN + LCLF                                 100, we use the augmentation popularized by Wide Residual
LGEN ∈ {LAR , LBERT } works even better. Similar find-            Networks: 4 pixels are reflection padded on each side, and
ings were reported by Radford et al. (2018).                      a 32 × 32 crop is randomly sampled from the padded image
                                                                  or its horizontal flip (Zagoruyko & Komodakis, 2016).
2.4. Linear Probing
                                                                  Once optimal hyperparameters are found, we fold our ex-
Extracting fixed features for linear probing follows a similar    perimental validation set back into the training set, retrain
procedure to fine-tuning, except that average pooling is not      the model, and report numbers on the respective test set.

## Page 4

Generative Pretraining from Pixels

3.2. Context Reduction                                             36 and d = 1024 and iGPT-S, a 76M parameter model with
                                                                   L = 24 and d = 512 to study the effect of model capacity
Because the memory requirements of the transformer de-
                                                                   on representation quality in a generative model.
coder scale quadratically with context length when using
dense attention, we must employ further techniques to re-          3.4. Training
duce context length. If we naively trained a transformer on
a sequence of length 2242 × 3, our attention logits would be       When pre-training, we use a batch size of 128 and train for
tens of thousands of times larger than those used in language      1000000 iterations using Adam with β1 = 0.9 and β2 =
models and even a single layer would not fit on a GPU. To          0.95. We sequentially try the learning rates 0.01, 0.003,
deal with this, we first resize our image to a lower resolution,   0.001, 0.0003, ..., stopping at the first local minimum. The
which we call the input resolution (IR). Our models have an        learning rate is warmed up for one epoch, and then decays
IR of 322 × 3, 482 × 3, 962 × 3, or 1922 × 3.                      to 0 following a cosine schedule. No dropout is used.

An IR of 322 × 3 is still quite computationally intensive.         When fine-tuning, we use the same batch size and Adam
While even lower IRs are tempting, prior work has demon-           hyperparameters. Here, we do not employ a cosine sched-
strated human performance on image classification begins           ule, and early stop once we reach the maximum validation
to drop rapidly below this size (Torralba et al., 2008). When      accuracy. Again, no dropout is used.
using an IR of 322 × 3 or 482 × 3, we instead further reduce       When running a linear probe on ImageNet, we follow recent
context size by a factor of 3 by clustering (R, G, B) pixel        literature and use SGD with momentum 0.9 and a high
values using k-means with k = 512. A similar approach              learning rate (we try the values 30, 10, 3, ... in the manner
was applied to spatial patches by Ranzato et al. (2014). We        described above) (He et al., 2019). We train for 1000000
call the resulting context length (322 or 482 ) the model          iterations with a cosine learning rate schedule. Finally, when
resolution (MR). Note that this reduction breaks permuta-          running a linear probe on CIFAR-10, CIFAR-100, or STL-
tion invariance of the color channels, but keeps the model         10, we use the L-BFGS algorithm for consistency with prior
spatially invariant.                                               results (Pedregosa et al., 2011).
To push performance on ImageNet linear probes, we also
work with IRs of 962 × 3 or 1922 × 3. Here, only clustering
                                                                   4. Experiments and Results
pixels produces a context that is still too large. Using a         We begin with experiments and results from the autore-
VQ-VAE (van den Oord et al., 2017) with a latent grid size         gressive formulation of iGPT. Comparisons with the BERT
of 482 , we can downsample our images and stay at a MR of          formulation appear in Section 4.6.
482 . We choose a latent vocabulary size of 4096, the lowest
size at which we do not observe reconstruction artifacts.          4.1. What Representation Works Best in a Generative
Our clustering of (R, G, B) values can also be interpreted              Model Without Latent Variables?
as the training of a VQ-VAE with an identity encoder and
decoder.
For the VQ-VAE architecture, we choose a small encoder
and decoder pair (< 1M parameters) to aid the sequence
Transformer in modeling latent codes. Although downsam-
pling with VQ-VAE destroys spatial permutation invariance,
the receptive field for a latent code is only 16 × 16 for an
IR of 962 × 3 and 34 × 34 for an IR of 1922 × 3. Because
the encoder is so small, information stays relatively local.
3.3. Model
                                                                   Figure 2. Representation quality heavily depends on the layer from
Our largest model, iGPT-L, is essentially identical to GPT-2.      which we extract features. In contrast with supervised models, the
Both models contain L = 48 layers, but we use an em-               best representations for these generative models lie in the middle of
bedding size of d = 1536 (vs 1600), resulting in a slightly        the network. We plot this unimodal dependence on depth showing
reduced parameter count (1.4B vs 1.5B). We use the same            linear probes on CIFAR-10, CIFAR-100, and STL-10.
model code as GPT-2, except that we initialize weights in
the layer-dependent fashion as in Sparse Transformer (Child        In supervised pre-training, representation quality tends to
et al., 2019) and zero-initialize all projections producing        increase monotonically with depth, such that the best rep-
logits.                                                            resentations lie at the penultimate layer (Zeiler & Fergus,
We also train iGPT-M, a 455M parameter model with L =              2014). Indeed, since a linear layer produces logits from pre-
                                                                   logits, a high performing classifier necessarily achieves high

## Page 5

Generative Pretraining from Pixels

accuracy on a linear probe of its pre-logits. If a downstream
task also involves classification, it is empirically validated
that penultimate features perform well.
With generative pre-training, it is not obvious whether a task
like pixel prediction is relevant to image classification. This
suggests that the penultimate layer of a model trained for
pixel prediction might not produce the most useful repre-
sentations for classification. Latent variable models such as
VAEs can avoid this issue by explicitly learning a represen-
tation of the input data, but deep autoregressive generative      Figure 3. Plot of representation quality as a function of validation
models have the same width and connectivity pattern at            generative loss. Each line tracks a model throughout generative
every layer. Our first experiment studies how representa-         pre-training: the dotted markers denote checkpoints at steps 65K,
tion quality varies over one set of candidate representations:    131K, 262K, 524K, and 1000K. The positive slope suggests a link
different layers of a generative model. We observe a very         between improved generative performance and improved represen-
different behavior from supervised learning: representations      tation quality. Larger models produce better representations than
first improve as a function of depth, and then, starting around   smaller ones both at the end of training and at the same value of
the middle layer, begin to deteriorate until the penultimate      validation loss.
layer (Figure 2).
This behavior potentially suggests that these generative mod-     Table 1. Comparing linear probe accuracies between our models
els operate in two phases. In the first phase, each position      and state-of-the-art models utilizing unsupervised ImageNet trans-
gathers information from its surrounding context in order         fer or supervised ImageNet transfer.
to build a more global image representation. In the second
phase, this contextualized input is used to solve the condi-       Model                   Acc    Unsup Transfer      Sup Transfer
tional next pixel prediction task. This could resemble the         CIFAR-10                              √
behavior of encoder-decoder architectures common across            AMDIM-L                 91.2                             √
                                                                   ResNet-152               94           √
deep learning, but learned within a monolithic architecture
                                                                   iGPT-L                  96.3
via a pre-training objective.
                                                                   CIFAR-100                             √
Consequently, when evaluating a generative model with
                                                                   AMDIM-L                 70.2                             √
a linear probe, it is important to search for the best layer.      ResNet-152               78           √
Taking the final layer on CIFAR-10 decreases performance           iGPT-L                  82.8
by 2.4%, the difference between a baseline and a state-of-
the-art result. In all settings, we find that the dependence of    STL-10                                √
                                                                   AMDIM-L                 94.2          √
representation quality on depth is strongly unimodal.
                                                                   iGPT-L (IR 322 ·3)      95.5          √
4.2. Better Generative Models Learn Better                         iGPT-L (IR 962 ·3)      97.1
     Representations
Using the linear probe as a tool for measuring representation     learned representations are useful across multiple datasets.
quality, we investigate whether better generative models (as      For this evaluation setting, we achieve state-of-the-art across
measured by log-prob on held-out data) also learn better          the entire spectrum of pre-training approaches (Table 1).
representations.                                                  For example, on CIFAR-10, our model achieves 96.3%,
In Figure 3, we see that as validation loss on the auto-          outperforming both AMDIM-L (pre-trained on ImageNet
regressive objective decreases throughout training, linear        without labels) and a ResNet-152 (pre-trained on ImageNet
probe accuracy increases as well. This trend holds across         with labels). In fact, on all three datasets a linear classifier fit
several model capacities, with higher capacity models             to the representations of iGPT-L outperforms the end-to-end
achieving better validation losses. This highlights the im-       supervised training of a WideResNet baseline.
portance of scale for our approach. Note that for a given         Note that our model is trained at the same input resolution
validation loss value, bigger models also perform better.         (IR) as CIFAR, whereas models trained at the standard Im-
                                                                  ageNet IR may experience distribution shock upon linear
4.3. Linear Probes on CIFAR and STL-10
                                                                  evaluation. As a counterpoint, though STL-10 has an IR
In addition to CIFAR-10, we also evaluate linear probes on        of 962 × 3, we still outperform AMDIM-L when we down-
CIFAR-100 and STL-10 (Figure 2) to check whether the              sample to 322 × 3 before linear probing. We also note that
                                                                  fine-tuning should allow models trained at high IR to adjust

## Page 6

Generative Pretraining from Pixels


Table 2. Comparing linear probe accuracies between our models        Table 3. Comparing fine-tuning performance between our models
and state-of-the-art self-supervised models. A blank input resolu-   and state-of-the-art models utilizing supervised ImageNet transfer.
tion (IR) corresponds to a model working at standard ImageNet        We also include AutoAugment, the best performing model trained
resolution. We report the best performing configuration for each     end-to-end on CIFAR. Table results: AutoAugment (Cubuk et al.,
contrastive method, finding that our models achieve comparable       2019), GPipe (Huang et al., 2019), EfficentNet (Tan & Le, 2019)
performance.
                                                                         Model             Acc     Unsup Transfer     Sup Transfer
    Method           IR      Params (M)      Features    Acc             CIFAR-10
    Rotation         orig.         86         8192      55.4             AutoAugment       98.5                            √
    iGPT-L          322 ·3       1362         1536      60.3             GPipe             99.0          √
    BigBiGAN         orig.         86         8192      61.3             iGPT-L            99.0
    iGPT-L          482 ·3       1362         1536      65.2
    AMDIM            orig.        626                   68.1             CIFAR-100                       √
    MoCo             orig.        375          8192     68.6             iGPT-L            88.5
    iGPT-L         1922 ·3       1362         16896     69.0             AutoAugment       89.3                            √
    CPC v2           orig.        303          8192     71.5             EfficientNet      91.7



                                                                     Because best-layer accuracy is insensitive to IR given a fixed
to low resolution input.
                                                                     MR, a finding also observed by Sandler et al. (2019), we
4.4. Linear Probes on ImageNet                                       conjecture that training on longer contexts (larger MRs) will
                                                                     yield the largest improvements in linear probe accuracy. We
Recently, there has been a resurgence of interest in unsuper-        also suspect that features from wider models will outperform
vised and self-supervised learning on ImageNet, evaluated            concatenated layerwise features, which tend to be correlated
using linear probes on ImageNet. This is a particularly              in residual networks (Kornblith et al., 2019).
difficult setting for us, since we cannot efficiently train at
the standard ImageNet input resolution (IR). Indeed, with a          4.5. Full Fine-tuning
model resolution (MR) of 322 , we achieve only 60.3% best-
                                                                     To achieve even higher accuracy on downstream tasks, we
layer linear probe accuracy. As with CIFAR-10, scale is
                                                                     adapt the entire model for classification through fine-tuning.
critical to our approach: iGPT-M achieves 54.5% accuracy
                                                                     Building off of the previous analysis, we tried attaching the
and iGPT-S achieves 41.9% accuracy.
                                                                     classification head to the layer with the best representations.
The first obvious optimization is to increase MR while stay-         Though this setup trains faster than one with the head at-
ing within accelerator memory limits. With a MR of 482 , we          tached at the end, the latter is able to leverage greater model
achieve a best-layer accuracy of 65.2% using 1536 features.          depth and eventually outperforms.
However, since contrastive methods report their best results
                                                                     On CIFAR-10, we achieve 99.0% accuracy and on CIFAR-
on 8192 features, we would ideally evaluate iGPT with an
                                                                     100, we achieve 88.5% accuracy after fine-tuning. We out-
embedding dimension 8192 for comparison. Training such
                                                                     perform AutoAugment, the best supervised model on these
a model is prohibitively expensive, so we instead concate-
                                                                     datasets, though we do not use sophisticated data augmenta-
nate features from multiple layers as an approximation. Our
                                                                     tion techniques. In fact, 99.0% ties GPipe, the best model
features tend to be correlated across layers, so we find that
                                                                     which pre-trains using ImageNet labels.
we need more of them to be competitive. If we concatenate
features from 11 layers centered at the best single layer, we        On ImageNet, we achieve 66.3% accuracy after fine-tuning
achieve an accuracy of 67.3% using 16896 features. Note              at MR 322 , a bump of 6% over linear probing. When fine-
that we achieve this accuracy both working at low resolution         tuning at MR 482 , we achieve 72.6% accuracy, with a simi-
and without 2D structure.                                            lar 7% bump over linear probing. However, our models still
                                                                     slightly underperform Isometric Neural Nets (Sandler et al.,
To push performance even further, we use the VQ-VAE
                                                                     2019), which achieves 70.2% at an IR of 282 × 3.
data preprocessing step described in section 3.2, sacrificing
local spatial invariance. Interestingly, when training on an         Finally, as a baseline for ImageNet fine-tuning, we train
IR of 1922 × 3 and a MR of 482 , the best-layer accuracy             the classification objective from a random initialization. At
remains unchanged at 65.3%. However, the benefit of work-            MR 482 , a model with tuned learning rate and dropout
ing with a higher IR is realized when we concatenate 11              achieves 53.2% after 18 epochs, 19.4% worse than the pre-
layers centered at the best single layer, giving us an accu-         trained model. Comparatively, the pre-trained model is
racy of 69.0%, competitive with recent contrastive learning          much quicker to fine-tune, achieving the same 53.2% loss
approaches (Table 2).                                                in roughly a single epoch.

## Page 7

Generative Pretraining from Pixels

When fine-tuning, it is important to search over learning
                                                                    Table 4. Comparing performance on low-data CIFAR-10. By lever-
rates again, as the optimal learning rate on the joint training
                                                                    aging many unlabeled ImageNet images, iGPT-L is able to outper-
objective is often an order of magnitude smaller than that          form methods such as Mean Teacher (Tarvainen & Valpola, 2017)
for pre-training. We also tried regularizing with dropout,          and MixMatch (Berthelot et al., 2019) but still underperforms the
though we did not observe any clear benefits. It is easy to         state of the art methods (Xie et al., 2019; Sohn et al., 2020). Our
overfit the classification objective on small datasets, so we       approach to semi-supervised learning is very simple since we only
employ early stopping based on validation accuracy.                 fit a logistic regression classifier on iGPT-L’s features without any
                                                                    data augmentation or fine-tuning - a significant difference from spe-
4.6. BERT                                                           cially designed semi-supervised approaches. Other results reported
                                                                    from FixMatch (Sohn et al., 2020).

                                                                       Model                40 labels     250 labels     4000 labels
                                                                       Mean Teacher                       32.3 ± 2.3      9.2 ± 0.2
                                                                       MixMatch           47.5 ± 11.5     11.0 ± 0.9      6.4 ± 0.1
                                                                       iGPT-L              26.8 ± 1.5     12.4 ± 0.6      5.7 ± 0.1
                                                                       UDA                 29.0 ± 5.9      8.8 ± 1.1      4.9 ± 0.2
                                                                       FixMatch RA         13.8 ± 3.4      5.1 ± 0.7      4.3 ± 0.1
                                                                       FixMatch CTA        11.4 ± 3.4      5.1 ± 0.3      4.3 ± 0.2




                                                                    4.7. Low-Data CIFAR-10 Classification
                                                                    Evaluations of unsupervised representations often reuse su-
                                                                    pervised learning datasets which have thousands to millions
Figure 4. Comparison of auto-regressive pre-training with BERT      of labeled examples. However, a representation which has
pre-training using iGPT-L at an input resolution of 322 × 3. Blue   robustly encoded a semantic concept should be exceedingly
bars display linear probe accuracy and orange bars display fine-    data efficient. As inspiration, we note that humans are able
tune accuracy. Bold colors show the performance boost from          to reliably recognize even novel concepts with a single ex-
ensembling BERT masks. We see that auto-regressive models           ample (Carey and Bartlett 1978). This motivates evaluating
produce much better features than BERT models after pre-training,
                                                                    performance in a low-data regime as well. It is also a more
but BERT models catch up after fine-tuning.
                                                                    realistic evaluation setting for the potential practical use-
                                                                    fulness of an approach since it better matches the common
                                                                    real-world scenario of an abundance of raw data but a lack
                                                                    of labels.
Given the success of BERT in language, we train iGPT-L
at an input resolution of 322 × 3 and a model resolution            In contrast with recent approaches for low-data classifica-
of 322 (Figure 4). On CIFAR-10, we observe that linear              tion, we do not make use of pseudo-labeling or data aug-
probe accuracy at every layer is worse than that of the auto-       mentation. Instead, we work directly on a subset of the raw
regressive model, with best-layer performance more than             supervised dataset, extracting features using our pre-trained
1% lower. Best-layer accuracy on ImageNet is 6% lower.              model, and training a linear classifier on those features.
However, during fine-tuning, BERT makes up much of this             As is standard in the low-data setting, we sample 5 random
gap. A fully fine-tuned CIFAR-10 model achieves 98.6%               subsets and report mean and standard deviation accuracies
accuracy, only 0.4% behind its auto-regressive counterpart,         (Table 4). On CIFAR-10, we find that with 4 labels per class,
while a fully fine-tuned ImageNet model achieves 66.5%,             we achieve 73.2% accuracy outperforming MixMatch with
slightly surpassing auto-regressive performance.                    much lower variance between runs and with 25 labels per
                                                                    class, we achieve 87.6% accuracy, though still significantly
Finally, because inputs to the BERT model are masked at
                                                                    lower than the state of the art, FixMatch.
training time, we must also mask them at evaluation time to
keep inputs in-distribution. This masking corruption may            Although we have established that large models are neces-
hinder the BERT model’s ability to correctly predict image          sary for producing good representations, large models are
classes. Therefore, we also try an evaluation scheme where          also difficult to fine-tune in the ultra-low data regime. In-
we sample 5 independent masks for each input and take the           deed, we find that iGPT-L quickly memorizes a 40-example
modal prediction, breaking ties at random. In this setting,         training set and fails to generalize well, achieving only
CIFAR-10 results are largely unchanged, but on ImageNet,            42.1% accuracy. We expect adapting recent approaches
we gain almost 1% on our linear probes and fine-tunes.              to semi-supervised learning will help in this setting.

## Page 8

Generative Pretraining from Pixels

5. Related Work                                                   and popularized by Oord et al. (2016) serving for the ba-
                                                                  sis of several papers similarly adapting transformers to the
Many generative models have been developed and evalu-             problem of generative image modeling (Parmar et al., 2018;
ated for their representation learning capabilities. Notably,     Child et al., 2019).
GANs (Goodfellow et al., 2014; Radford et al., 2015; Don-
ahue et al., 2016) and VAEs (Kingma & Welling, 2013;              Ke et al. (2018) introduced the pixel-by-pixel CIFAR10 task
Kingma et al., 2014; Higgins et al., 2017) have been well-        and first benchmarked the performance of a 1D sequence
studied.                                                          transformer on a competitive image classification dataset.
                                                                  Rives et al. (2019) similarly investigates whether the recent
As of yet, most generative model based approaches have            success of unsupervised pre-training in NLP applies to other
not been competitive with supervised and self-supervised          domains, observing promising results on protein sequence
methods in the image domain. A notable exception is Big-          data.
BiGAN (Donahue & Simonyan, 2019) which first demon-
strated that sufficiently high fidelity generative models learn   6. Discussion and Conclusion
image representations which are competitive with other self-
supervised methods.                                               Our results suggest that generative image modeling contin-
                                                                  ues to be a promising route to learn high-quality unsuper-
Many self-supervised approaches focus on designing aux-           vised image representations. Simply predicting pixels learns
iliary objectives which support the learning of useful rep-       state of the art representations for low resolution datasets.
resentations without attempting to directly model the input       In high resolution settings, our approach is also competitive
data. Examples include surrogate classification (Dosovit-         with other self-supervised results on ImageNet.
skiy et al., 2015), jigsaw puzzle solving (Noroozi & Favaro,
2016), and rotation prediction (Gidaris et al., 2018). A clus-    However, our experiments also demonstrate several areas
ter of similar approaches based on contrastive losses com-        for improvement. We currently model low resolution in-
paring various views and transformations of input images          puts with self-attention. By comparison, most other self-
have recently driven significant progress in self-supervised      supervised results use CNN based encoders that easily work
learning (Hjelm et al., 2018; Bachman et al., 2019; Tian          with high resolution images. It is not immediately obvious
et al., 2019).                                                    how to best bridge the gap between performant autoregres-
                                                                  sive and discriminative models. Additionally, we observed
Among contrastive approaches, our work is most similar            that our approach requires large models in order to learn
to Contrast Predictive Coding (Oord et al., 2018) which           high quality representations. iGPT-L has 2 to 3 times as
also utilizes a autoregressive prediction objective, but in a     many parameters as similarly performing models on Ima-
learned latent space, and to Selfie (Trinh et al., 2019) which    geNet and uses more compute.
trains a bidirectional self-attention architecture on top of a
standard convolutional network to differentiate correct vs        Although dense self-attention was a deliberate choice for
wrong patches.                                                    this work due to it being domain agnostic and widely used in
                                                                  NLP, it becomes very memory and computationally expen-
Our work is directly inspired by the success of generative        sive due to its quadratic scaling with sequence length. We
pre-training methods developed for Natural Language Pro-          mitigated this via the context reduction techniques discussed
cessing. These methods predict some parts of a piece of text      in section 3.2 but it is still a significant limitation. Future
conditioned on other parts. Our work explores two training        work could instead address this via architectural changes by
objectives in this framework, autoregressive prediction as        exploring more efficient self-attention approaches. Several
originally explored for modern neural sequence models by          promising techniques have recently been developed such as
Dai & Le (2015), and a denoising objective, similar to BERT       local 2D relative attention (Bello et al., 2019; Ramachan-
(Devlin et al., 2018). The context in-painting approach of        dran et al., 2019), sparse attention patterns (Child et al.,
Pathak et al. (2016) also explores pre-training by predict-       2019), locality sensitive hashing (Kitaev et al., 2020), and
ing corruptions but predicts large regions of high-resolution     multiscale modeling (Menick & Kalchbrenner, 2018).
images.
                                                                  Finally, our results, considered together with Donahue &
Kolesnikov et al. (2019); Goyal et al. (2019) conducted           Simonyan (2019), suggest revisiting the representation learn-
rigorous investigations of existing self-supervised methods.      ing capabilities of other families of generative models such
Several of our findings are consistent with their results, in-    as flows (Dinh et al., 2014; Kingma & Dhariwal, 2018)
cluding the benefits of scale and the non-monotonic perfor-       and VAEs in order to study whether they show similarly
mance of representations with depth in certain architectures.     competitive representation learning capabilities.
Expressive autoregressive models tractably optimizing like-
lihood were first applied to images by Uria et al. (2013)

## Page 9

Generative Pretraining from Pixels

References                                                        Dosovitskiy, A., Fischer, P., Springenberg, J. T., Riedmiller,
                                                                    M., and Brox, T. Discriminative unsupervised feature
Ba, J. L., Kiros, J. R., and Hinton, G. E. Layer normalization.
                                                                    learning with exemplar convolutional neural networks.
  arXiv preprint arXiv:1607.06450, 2016.
                                                                    IEEE transactions on pattern analysis and machine intel-
Bachman, P., Hjelm, R. D., and Buchwalter, W. Learning              ligence, 38(9):1734–1747, 2015.
  representations by maximizing mutual information across
  views. In Advances in Neural Information Processing             Erhan, D., Bengio, Y., Courville, A., Manzagol, P.-A., Vin-
  Systems, pp. 15509–15519, 2019.                                   cent, P., and Bengio, S. Why does unsupervised pre-
                                                                    training help deep learning? Journal of Machine Learn-
Bello, I., Zoph, B., Vaswani, A., Shlens, J., and Le, Q. V.         ing Research, 11(Feb):625–660, 2010.
  Attention augmented convolutional networks. In Proceed-
  ings of the IEEE International Conference on Computer           Gidaris, S., Singh, P., and Komodakis, N. Unsupervised rep-
  Vision, pp. 3286–3295, 2019.                                      resentation learning by predicting image rotations. arXiv
                                                                    preprint arXiv:1803.07728, 2018.
Berthelot, D., Carlini, N., Goodfellow, I., Papernot, N.,
  Oliver, A., and Raffel, C. A. Mixmatch: A holistic              Glorot, X. and Bengio, Y. Understanding the difficulty
  approach to semi-supervised learning. In Advances in              of training deep feedforward neural networks. In Pro-
  Neural Information Processing Systems, pp. 5050–5060,             ceedings of the thirteenth international conference on
  2019.                                                             artificial intelligence and statistics, pp. 249–256, 2010.

Child, R., Gray, S., Radford, A., and Sutskever, I. Gen-          Gomez, A. N., Ren, M., Urtasun, R., and Grosse, R. B. The
  erating long sequences with sparse transformers. arXiv            reversible residual network: Backpropagation without
  preprint arXiv:1904.10509, 2019.                                  storing activations. In Advances in neural information
                                                                    processing systems, pp. 2214–2224, 2017.
Coates, A., Ng, A., and Lee, H. An analysis of single-
  layer networks in unsupervised feature learning. In Pro-        Goodfellow, I., Pouget-Abadie, J., Mirza, M., Xu, B.,
  ceedings of the fourteenth international conference on           Warde-Farley, D., Ozair, S., Courville, A., and Bengio,
  artificial intelligence and statistics, pp. 215–223, 2011.       Y. Generative adversarial nets. In Advances in neural
                                                                    information processing systems, pp. 2672–2680, 2014.
Cubuk, E., Zoph, B., Mane, D., Vasudevan, V., and Le, Q. V.
  Autoaugment: Learning augmentation strategies from              Goyal, P., Mahajan, D., Gupta, A., and Misra, I. Scaling and
  data, 2019.                                                       benchmarking self-supervised visual representation learn-
                                                                    ing. In Proceedings of the IEEE International Conference
Dai, A. M. and Le, Q. V. Semi-supervised sequence learning.
                                                                    on Computer Vision, pp. 6391–6400, 2019.
  In Advances in neural information processing systems,
  pp. 3079–3087, 2015.                                            Graves, A. and Jaitly, N. Towards end-to-end speech recog-
                                                                    nition with recurrent neural networks. In International
Devlin, J., Chang, M.-W., Lee, K., and Toutanova, K. Bert:
                                                                    conference on machine learning, pp. 1764–1772, 2014.
  Pre-training of deep bidirectional transformers for lan-
  guage understanding. arXiv preprint arXiv:1810.04805,           He, K., Fan, H., Wu, Y., Xie, S., and Girshick, R. Mo-
  2018.                                                             mentum contrast for unsupervised visual representation
Dinh, L., Krueger, D., and Bengio, Y. Nice: Non-linear              learning. arXiv preprint arXiv:1911.05722, 2019.
  independent components estimation. arXiv preprint
                                                                  Hénaff, O. J., Razavi, A., Doersch, C., Eslami, S., and Oord,
  arXiv:1410.8516, 2014.
                                                                    A. v. d. Data-efficient image recognition with contrastive
Doersch, C., Gupta, A., and Efros, A. A. Unsupervised               predictive coding. arXiv preprint arXiv:1905.09272,
 visual representation learning by context prediction. In           2019.
 Proceedings of the IEEE International Conference on
 Computer Vision, pp. 1422–1430, 2015.                            Higgins, I., Matthey, L., Pal, A., Burgess, C., Glorot, X.,
                                                                    Botvinick, M., Mohamed, S., and Lerchner, A. beta-
Donahue, J. and Simonyan, K. Large scale adversarial rep-           vae: Learning basic visual concepts with a constrained
  resentation learning. In Advances in Neural Information           variational framework. 2017.
 Processing Systems, pp. 10541–10551, 2019.
                                                                  Hinton, G. E., Osindero, S., and Teh, Y.-W. A fast learning
Donahue, J., Krähenbühl, P., and Darrell, T. Adversarial          algorithm for deep belief nets. Neural computation, 18
  feature learning. arXiv preprint arXiv:1605.09782, 2016.          (7):1527–1554, 2006.

## Page 10

Generative Pretraining from Pixels

Hjelm, R. D., Fedorov, A., Lavoie-Marchildon, S., Grewal,        Krizhevsky, A., Sutskever, I., and Hinton, G. E. Imagenet
  K., Bachman, P., Trischler, A., and Bengio, Y. Learning          classification with deep convolutional neural networks.
  deep representations by mutual information estimation            In Advances in neural information processing systems,
  and maximization. arXiv preprint arXiv:1808.06670,               pp. 1097–1105, 2012.
  2018.
                                                                 Larochelle, H. and Murray, I. The neural autoregressive
Howard, J. and Ruder, S. Universal language model                  distribution estimator. In Proceedings of the Fourteenth
  fine-tuning for text classification. arXiv preprint              International Conference on Artificial Intelligence and
  arXiv:1801.06146, 2018.                                          Statistics, pp. 29–37, 2011.
Huang, P.-S., Avron, H., Sainath, T. N., Sindhwani, V., and
                                                                 Lasserre, J. A., Bishop, C. M., and Minka, T. P. Principled
  Ramabhadran, B. Kernel methods match deep neural net-
                                                                   hybrids of generative and discriminative models. In 2006
 works on timit. In 2014 IEEE International Conference
                                                                   IEEE Computer Society Conference on Computer Vision
  on Acoustics, Speech and Signal Processing (ICASSP),
                                                                   and Pattern Recognition (CVPR’06), volume 1, pp. 87–
  pp. 205–209. IEEE, 2014.
                                                                   94. IEEE, 2006.
Huang, Y., Cheng, Y., Bapna, A., Firat, O., Chen, D., Chen,
  M., Lee, H., Ngiam, J., Le, Q. V., Wu, Y., et al. Gpipe:       Lee, H., Grosse, R., Ranganath, R., and Ng, A. Y. Convo-
  Efficient training of giant neural networks using pipeline       lutional deep belief networks for scalable unsupervised
  parallelism. In Advances in Neural Information Process-          learning of hierarchical representations. In Proceedings
  ing Systems, pp. 103–112, 2019.                                  of the 26th annual international conference on machine
                                                                   learning, pp. 609–616, 2009.
Ioffe, S. and Szegedy, C. Batch normalization: Accelerating
   deep network training by reducing internal covariate shift.   May, A., Garakani, A. B., Lu, Z., Guo, D., Liu, K., Bellet,
   arXiv preprint arXiv:1502.03167, 2015.                         A., Fan, L., Collins, M., Hsu, D., Kingsbury, B., et al.
                                                                  Kernel approximation methods for speech recognition.
Ke, N. R., GOYAL, A. G. A. P., Bilaniuk, O., Binas, J.,           arXiv preprint arXiv:1701.03577, 2017.
  Mozer, M. C., Pal, C., and Bengio, Y. Sparse attentive
  backtracking: Temporal credit assignment through re-           Menick, J. and Kalchbrenner, N. Generating high fidelity im-
  minding. In Advances in neural information processing           ages with subscale pixel networks and multidimensional
  systems, pp. 7640–7651, 2018.                                   upscaling. arXiv preprint arXiv:1812.01608, 2018.
Kingma, D. P. and Ba, J. Adam: A method for stochastic
                                                                 Mikolov, T., Sutskever, I., Chen, K., Corrado, G. S., and
  optimization. CoRR, abs/1412.6980, 2014.
                                                                  Dean, J. Distributed representations of words and phrases
Kingma, D. P. and Dhariwal, P. Glow: Generative flow              and their compositionality. In Advances in neural infor-
  with invertible 1x1 convolutions. In Advances in Neural         mation processing systems, pp. 3111–3119, 2013.
  Information Processing Systems, pp. 10215–10224, 2018.
                                                                 Misra, I. and van der Maaten, L. Self-supervised learn-
Kingma, D. P. and Welling, M. Auto-encoding variational           ing of pretext-invariant representations. arXiv preprint
  bayes. arXiv preprint arXiv:1312.6114, 2013.                    arXiv:1912.01991, 2019.
Kingma, D. P., Mohamed, S., Rezende, D. J., and Welling,         Mohamed, A.-r., Dahl, G., and Hinton, G. Deep belief
  M. Semi-supervised learning with deep generative mod-           networks for phone recognition. 2009.
  els. In Advances in neural information processing sys-
  tems, pp. 3581–3589, 2014.                                     Nair, V. and Hinton, G. E. Rectified linear units improve
                                                                   restricted boltzmann machines. In Proceedings of the 27th
Kitaev, N., Kaiser, Ł., and Levskaya, A. Reformer: The
                                                                   international conference on machine learning (ICML-10),
  efficient transformer. arXiv preprint arXiv:2001.04451,
                                                                   pp. 807–814, 2010.
  2020.
Kolesnikov, A., Zhai, X., and Beyer, L. Revisiting self-         Noroozi, M. and Favaro, P. Unsupervised learning of visual
  supervised visual representation learning. In Proceedings        representations by solving jigsaw puzzles. In European
  of the IEEE conference on Computer Vision and Pattern            Conference on Computer Vision, pp. 69–84. Springer,
  Recognition, pp. 1920–1929, 2019.                                2016.

Kornblith, S., Norouzi, M., Lee, H., and Hinton, G. Simi-        Oord, A. v. d., Kalchbrenner, N., and Kavukcuoglu,
  larity of neural network representations revisited. arXiv        K. Pixel recurrent neural networks. arXiv preprint
  preprint arXiv:1905.00414, 2019.                                 arXiv:1601.06759, 2016.

## Page 11

Generative Pretraining from Pixels

Oord, A. v. d., Li, Y., and Vinyals, O. Representation learn-    Sandler, M., Baccash, J., Zhmoginov, A., and Howard, A.
  ing with contrastive predictive coding. arXiv preprint           Non-discriminative data or weak model? on the relative
  arXiv:1807.03748, 2018.                                          importance of data and model resolution. In Proceedings
                                                                   of the IEEE International Conference on Computer Vision
Paine, T. L., Khorrami, P., Han, W., and Huang, T. S. An           Workshops, pp. 0–0, 2019.
  analysis of unsupervised pre-training in light of recent
  advances. arXiv preprint arXiv:1412.6597, 2014.                Sohn, K., Berthelot, D., Li, C.-L., Zhang, Z., Carlini, N.,
                                                                   Cubuk, E. D., Kurakin, A., Zhang, H., and Raffel, C. Fix-
Parmar, N., Vaswani, A., Uszkoreit, J., Kaiser, Ł., Shazeer,       match: Simplifying semi-supervised learning with consis-
  N., Ku, A., and Tran, D. Image transformer. arXiv                tency and confidence. arXiv preprint arXiv:2001.07685,
  preprint arXiv:1802.05751, 2018.                                 2020.

Pathak, D., Krahenbuhl, P., Donahue, J., Darrell, T., and        Tan, M. and Le, Q. V. Efficientnet: Rethinking model
  Efros, A. A. Context encoders: Feature learning by               scaling for convolutional neural networks. arXiv preprint
  inpainting. In Proceedings of the IEEE conference on             arXiv:1905.11946, 2019.
  computer vision and pattern recognition, pp. 2536–2544,        Tarvainen, A. and Valpola, H. Mean teachers are better role
  2016.                                                            models: Weight-averaged consistency targets improve
                                                                   semi-supervised deep learning results. In Advances in
Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V.,
                                                                   neural information processing systems, pp. 1195–1204,
  Thirion, B., Grisel, O., Blondel, M., Prettenhofer, P.,
                                                                   2017.
  Weiss, R., Dubourg, V., Vanderplas, J., Passos, A., Cour-
  napeau, D., Brucher, M., Perrot, M., and Duchesnay, E.         Tian, Y., Krishnan, D., and Isola, P. Contrastive multiview
  Scikit-learn: Machine learning in Python. Journal of             coding. arXiv preprint arXiv:1906.05849, 2019.
  Machine Learning Research, 12:2825–2830, 2011.
                                                                 Torralba, A., Fergus, R., and Freeman, W. T. 80 million tiny
Peters, M. E., Neumann, M., Iyyer, M., Gardner, M., Clark,         images: A large data set for nonparametric object and
  C., Lee, K., and Zettlemoyer, L. Deep contextualized             scene recognition. IEEE transactions on pattern analysis
  word representations. arXiv preprint arXiv:1802.05365,           and machine intelligence, 30(11):1958–1970, 2008.
  2018.
                                                                 Trinh, T. H., Luong, M.-T., and Le, Q. V. Selfie: Self-
                                                                   supervised pretraining for image embedding. arXiv
Radford, A., Metz, L., and Chintala, S. Unsupervised rep-
                                                                   preprint arXiv:1906.02940, 2019.
  resentation learning with deep convolutional generative
  adversarial networks. arXiv preprint arXiv:1511.06434,         Uria, B., Murray, I., and Larochelle, H. Rnade: The real-
  2015.                                                            valued neural autoregressive density-estimator. In Ad-
                                                                   vances in Neural Information Processing Systems, pp.
Radford, A., Narasimhan, K., Salimans, T., and Sutskever,          2175–2183, 2013.
  I. Improving language understanding by generative pre-
  training. 2018.                                                van den Oord, A., Vinyals, O., et al. Neural discrete repre-
                                                                   sentation learning. In Advances in Neural Information
Radford, A., Wu, J., Child, R., Luan, D., Amodei, D., and          Processing Systems, pp. 6306–6315, 2017.
  Sutskever, I. Language models are unsupervised multitask
  learners. 2019.                                                Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones,
                                                                   L., Gomez, A. N., Kaiser, Ł., and Polosukhin, I. Atten-
Ramachandran, P., Parmar, N., Vaswani, A., Bello, I., Lev-         tion is all you need. In Advances in neural information
  skaya, A., and Shlens, J. Stand-alone self-attention in          processing systems, pp. 5998–6008, 2017.
  vision models. arXiv preprint arXiv:1906.05909, 2019.
                                                                 Vincent, P., Larochelle, H., Bengio, Y., and Manzagol, P.-A.
Ranzato, M., Szlam, A., Bruna, J., Mathieu, M., Collobert,         Extracting and composing robust features with denoising
  R., and Chopra, S. Video (language) modeling: a baseline         autoencoders. In Proceedings of the 25th international
  for generative models of natural videos. arXiv preprint          conference on Machine learning, pp. 1096–1103, 2008.
  arXiv:1412.6604, 2014.                                         Xie, Q., Dai, Z., Hovy, E., Luong, M.-T., and Le,
                                                                   Q. V. Unsupervised data augmentation. arXiv preprint
Rives, A., Goyal, S., Meier, J., Guo, D., Ott, M., Zitnick,        arXiv:1904.12848, 2019.
  C. L., Ma, J., and Fergus, R. Biological structure and func-
  tion emerge from scaling unsupervised learning to 250          Zagoruyko, S. and Komodakis, N. Wide residual networks.
  million protein sequences. bioRxiv, pp. 622803, 2019.            arXiv preprint arXiv:1605.07146, 2016.

## Page 12

Generative Pretraining from Pixels

                                                                    network. The decoder block mirrors this with a residual
Table 5. Learning rates used for each model, objective, and input
                                                                    network, ReLU, and an upsampling transposed convolution.
resolution (IR) combination.
                                                                    All resampling convolutions use stride 2 × 2 and kernel size
                                                                    4 × 4. To get 482 MR from 962 × 3 IR, the encoder and
    Model         Objective          IR       Learning Rate
                                                                    decoder each use one of the blocks described above. For
                                     2
    iGPT-S     auto-regressive     32 × 3          0.003            compressing 1922 × 3 IR to 482 MR, two stacked blocks are
    iGPT-M     auto-regressive     322 × 3         0.003            needed. Our residual networks have the same architecture
    iGPT-L     auto-regressive     322 × 3         0.001
    iGPT-L     auto-regressive     482 × 3          0.01
                                                                    as the one in (van den Oord et al., 2017), but use 32 hidden
    iGPT-L     auto-regressive     962 × 3         0.003            units in the residual branch. For resampling convolutions
    iGPT-L     auto-regressive    1922 × 3          0.01            and the VQ codebook, we use 64 channels.
    iGPT-S         BERT            322 × 3          0.01
                                                                    While our autoencoders are tiny (fewer than 200K param-
    iGPT-M         BERT            322 × 3         0.003
    iGPT-L         BERT            322 × 3         0.001            eters), foreground reconstruction quality from our models
                                                                    is similar to that of much larger (40M parameter) autoen-
                                                                    coders as long as a large codebook is used. In fact, we
Zeiler, M. D. and Fergus, R. Visualizing and understand-            found that increasing the autoencoder size results in codes
  ing convolutional networks. In European conference on             that are harder for the prior to compress. We use a vocab
  computer vision, pp. 818–833. Springer, 2014.                     size of 4096, which puts more parameters (262K) in the VQ
                                                                    embeddings than the autoencoders themselves.
                                                                    We experimented with L1 and L2 reconstruction losses,
A. Experimental details                                             and found that L2 reconstructs textures marginally better
                                                                    as shown in Figure 5. After rescaling reconstruction and
A.1. Hyperparameters                                                commitment losses to unit variance, we chose a commit-
In Table 5, we present the learning rates used to train each        ment cost coefficient β2 = 0.02 based on visual inspection
model in the paper. When using too high a learning rate,            of reconstructed images. We used Adam (Kingma & Ba,
we observe an irrecoverable loss spike early on in training.        2014) with a learning rate of 0.0001 to learn the autoencoder
Conversely, with too low a learning rate, training is stable        weights.
but loss improves slowly and eventually underperforms. As           Following (van den Oord et al., 2017), we updated the
we increase model size, the irrecoverable loss spike occurs         codebook using an exponential moving average (EMA).
at even lower learning rates. This motivates our procedure          While EMA is fairly robust, we still observed a small de-
of sequentially searching learning rates from large to small        gree of codebook collapse with a large vocabulary size.
and explains why larger models use lower learning rates             To combat this, we considered a VQ code dead if its us-
than smaller models at fixed input resolution.                      age fell below 10% of its expected usage ((batch size) ×
We used an Adam β2 of 0.95 instead of the default 0.999             (MR)/(codebook size)) = 128 × 482 /4096 = 72), and
because the latter causes loss spikes during training. We           revived it to take on a value near a live code.
did not use weight decay because applying a small weight
decay of 0.01 did not change representation quality.                B. Samples
On iGPT-S, we found small gains in representation quality           Although our goal is not explicitly to produce high quality
from using float32 instead of float16, from untying the token       samples, training an auto-regressive objective gives us this
embedding matrix and the matrix producing token logits,             capability. Note that we cannot use class conditioning to
and from zero initializing the matrices producing token and         improve sample quality since we do not have access to labels
class logits. We applied these settings to all models.              during pre-training. Below, we show class-unconditional
When training BERT models, one additional hyperparameter            samples from iGPT-L with IR 322 × 3 (Figure 6) and with
is the masking probability, set to 15% in Devlin et al. (2018).     IR 962 × 3 (Figure 7).
We also tried higher masking rates of 20%, 25%, 30%, and
35%, finding that 20% matched the performance of 15%,
though higher probabilities decreased performance.

A.2. VQ-VAE
Our VQ-VAE models largely follow the original approach
in (van den Oord et al., 2017). Each encoder block con-
sists of a downsampling convolution, ReLU, and a residual

## Page 13

Generative Pretraining from Pixels




Figure 5. We compressed 962 × 3 IR to 322 MR using VQ-VAE
with L1 (middle) and L2 (bottom) losses. Both reconstructions are
generally almost as good as the groundtruth (top), but L1 tends to
produce slightly more diffuse images.




                                                                     Figure 7. Class-unconditional samples at temperature 0.98 from
                                                                     iGPT-L trained on input images of resolution 962 × 3.




Figure 6. Class-unconditional samples at temperature 1.0 from
iGPT-L trained on input images of resolution 322 × 3.
