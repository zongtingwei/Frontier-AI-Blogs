# Transfer of Adversarial Robustness Between Perturbation Types

Source: https://arxiv.org/pdf/1905.01034

## Page 1

Transfer of Adversarial Robustness Between Perturbation Types


                                                           Daniel Kang * 1 2 Yi Sun * 1 3 Tom Brown 1 Dan Hendrycks 4 Jacob Steinhardt 1


                                                                  Abstract                                   tion, considerable work has focused on robustness to “L∞ -
                                                                                                             bounded” perturbations (perturbations with bounded per-
                                             We study the transfer of adversarial robustness of
                                                                                                             pixel magnitude) (Goodfellow et al., 2014; Madry et al.,
                                             deep neural networks between different perturba-




arXiv:1905.01034v1 [cs.LG] 3 May 2019
                                                                                                             2017; Xie et al., 2018). However, models hardened against
                                             tion types. While most work on adversarial exam-
                                                                                                             L∞ -bounded perturbations are still vulnerable to even small,
                                             ples has focused on L∞ and L2 -bounded pertur-
                                                                                                             perceptually minor departures from this family, such as
                                             bations, these do not capture all types of perturba-
                                                                                                             small rotations and translations (Engstrom et al., 2017).
                                             tions available to an adversary. The present work
                                                                                                             Meanwhile, researchers continue to develop creative attacks
                                             evaluates 32 attacks of 5 different types against
                                                                                                             that are difficult to even mathematically specify, such as
                                             models adversarially trained on a 100-class sub-
                                                                                                             fake eyeglasses, adversarial stickers, and 3D-printed objects
                                             set of ImageNet. Our empirical results suggest
                                                                                                             (Sharif et al., 2018; Brown et al., 2017; Athalye et al., 2017).
                                             that evaluating on a wide range of perturbation
                                             sizes is necessary to understand whether adver-                 The perspective of this paper is that any single, simple-to-
                                             sarial robustness transfers between perturbation                define type of perturbation is likely insufficient to capture
                                             types. We further demonstrate that robustness                   what a deployed model will be subject to in the real world.
                                             against one perturbation type may not always im-                To address this, we investigate robustness of models with
                                             ply and may sometimes hurt robustness against                   respect to a broad range of perturbation types. We start with
                                             other perturbation types. In light of these results,            the following question:
                                             we recommend evaluation of adversarial defenses
                                             take place on a diverse range of perturbation types                  When and how much does robustness to one type
                                             and sizes.                                                           of perturbation transfer to other perturbations?

                                                                                                             We study this question using adversarial training, a strong
                                                                                                             technique for adversarial defense applicable to any fixed at-
                                        1. Introduction                                                      tack (Goodfellow et al., 2014; Madry et al., 2017). We eval-
                                                                                                             uate 32 attacks of 5 different types–L∞ (Goodfellow et al.,
                                        Deep networks have shown remarkable accuracy on bench-
                                                                                                             2014), L2 (Carlini & Wagner, 2017), L1 (Chen et al., 2018),
                                        mark tasks (He et al., 2016), but can also be fooled by
                                                                                                             elastic deformations (Xiao et al., 2018), and JPEG (Shin &
                                        imperceptible changes to inputs, known as adversarial ex-
                                                                                                             Song, 2017)–against adversarially trained ResNet-50 mod-
                                        amples (Goodfellow et al., 2014). In response, researchers
                                                                                                             els on a 100-class subset of full-resolution ImageNet.
                                        have studied the robustness of models, or how well mod-
                                        els generalize in the presence of (potentially adversarial)          Our results provide empirical evidence that models robust
                                        bounded perturbations to inputs.                                     under one perturbation type are not necessarily robust under
                                                                                                             other natural perturbation types. We show that:
                                        How can we tell if a model is robust? Evaluating model ro-
                                        bustness is challenging because, while evaluating accuracy             1. Evaluating on a carefully chosen range of perturbation
                                        only requires a fixed distribution, evaluating the robustness             sizes is important for measuring robustness transfer.
                                        of a model requires that the model have good performance
                                                                                                               2. Adversarial training against the elastic deformation
                                        in the presence of many, potentially hard to anticipate and
                                                                                                                  attack demonstrates that adversarial robustness against
                                        model, perturbations. In the context of image classifica-
                                                                                                                  one perturbation type can transfer poorly to and at
                                           *
                                             Equal contribution, alphabetical 1 OpenAI, San Francisco, CA,        times hurt robustness to other perturbation types.
                                        USA 2 Department of Computer Science, Stanford University, Palo        3. Adversarial training against the L2 attack may be better
                                        Alto, CA, USA 3 Department of Mathematics, Columbia Univer-
                                        sity, New York, NY, USA 4 Department of Electrical Engineering            than training against the widely used L∞ attack.
                                        and Computer Science, UC Berkeley, Berkeley, CA, USA. Corre-
                                        spondence to: Daniel Kang <ddkang@stanford.edu>.                     While any given set of perturbation types may not encom-
                                                                                                             pass all potential perturbations that can occur in practice, our
                                        Copyright 2019 by the author(s).                                     results demonstrate that robustness can fail to transfer even

## Page 2

Transfer of Adversarial Robustness Between Perturbation Types

across a small but diverse set of perturbation types. Prior
work in this area (Sharma & Chen, 2017; Jordan et al., 2019;
Tramèr & Boneh, 2019) has studied transfer using single
values of ε for each attack on lower resolution datasets; we
believe our larger-scale study provides a more comprehen-
sive and interpretable view on transfer between these attacks.               clean                L∞                    L2
We therefore suggest considering performance against sev-
eral different perturbation types and sizes as a first step for
rigorous evaluation of adversarial defenses.

2. Adversarial attacks
We consider five types of adversarial attacks under the fol-                  L1                 JPEG                 elastic
lowing framework. Let f : R3×224×224 → R100 be a
                                                                    Figure 1. Sample attacked images with label “black swan” for ε at
model mapping images to logits1 , and let `(f (x), y) denote        the top end of our range.
the cross-entropy loss. For an input x with true label y and
a target class y 0 6= y, the attacks attempt to find x0 such that
                                                                    As discussed in Shin & Song (2017) as a defense, JPEG
  1. the attacked image x0 is a perturbation of x, constrained      compression applies a lossy linear transformation based on
     in a sense which differs for each attack, and                  the discrete cosine transform (denoted by JPEG) to image
  2. the loss `(f (x0 ), y 0 ) is minimized (targeted attack).      space, followed by quantization. The JPEG attack, which
                                                                    we believe is new to this work, imposes on the attacked
We consider the targeted setting and the following attacks,
                                                                    image x0 an L∞ -constraint in this transformed space:
described in more detail below:
  • L∞ (Goodfellow et al., 2014)                                                   kJPEG(x) − JPEG(x0 )k∞ ≤ ε.

  • L2 (Szegedy et al., 2013; Carlini & Wagner, 2017)               We optimize z = JPEG(x0 ) with randomly initialized PGD
  • L1 (Chen et al., 2018)                                          and apply a right inverse of JPEG to obtain the attacked
                                                                    image.
  • JPEG
  • Elastic deformation (Xiao et al., 2018)                         The elastic deformation attack allows perturbations

The L∞ and L2 attacks are standard in the adversarial ex-                                 x0 = Flow(x, V ),
amples literature (Athalye et al., 2018; Papernot et al., 2016;
Madry et al., 2017; Carlini & Wagner, 2017) and we chose            where V : {1, . . . , 224}2 → R2 is a vector field on pixel
the remaining attacks for diversity in perturbation type. We        space, and Flow sets the value of pixel (i, j) to the (bilinearly
now describe each attack, with sample images in Figure 1            interpolated) value at (i, j) + V (i, j). We constrain V to be
and Appendix A. We clamp output pixel values to [0, 255].           the convolution of a vector field W with a 25 × 25 Gaussian
                                                                    kernel with standard deviation 3, and enforce that
For Lp attacks with p ∈ {1, 2, ∞}, the constraint allows an
image x ∈ R3×224×224 , viewed as a vector of RGB pixel                     kW (i, j)k∞ ≤ ε          for i, j ∈ {1, . . . , 224}.
values, to be modified to an attacked image x0 = x + δ with
                                                                    We optimize the value of W with randomly initialized PGD.
                       kx0 − xkp ≤ ε,                               Note that our attack differs in details from Xiao et al. (2018),
                                                                    but is similar in spirit.
where k · kp denotes the Lp -norm on R3×224×224 . For the
L∞ and L2 attacks, we optimize using randomly-initialized
projected gradient descent (PGD), which optimizes the per-          3. Experiments
turbation δ by gradient descent and projection to the L∞
                                                                    We measure transfer of adversarial robustness by evaluating
and L2 balls (Madry et al., 2017). For the L1 attack, we use
                                                                    our attacks against adversarially trained models. For each
the randomly-initialized Frank-Wolfe algorithm (Frank &
                                                                    attack, we adversarially train models against the attack for
Wolfe, 1956), detailed in Appendix C. We believe that our
                                                                    a range of perturbation sizes ε. We then evaluate each
Frank-Wolfe algorithm is more principled than the optimiza-
                                                                    adversarially trained model against each attack, giving the
tion used in existing L1 attacks such as EAD.
                                                                    2-dimensional accuracy grid of attacks evaluated against
   1
     For all experiments, the input is a 224 × 224 image, and the   adversarially trained models shown in Figure 2 (analyzed in
output is one of 100 classes.                                       detail in Section 3.2).

## Page 3

Transfer of Adversarial Robustness Between Perturbation Types

                                                                                                                                                                                            1.0
                                   Normal training     86       28 2   1   1   1   1   60 13 1   1   1   1      70 45 15 3    1    1   1   23 2   1   1   1   1   78 49 7   1   1   1   1


                                        L∞ ε = 1       85       83 68 14 1     1   1   84 80 49 4    1   1      79 69 43 12 2      1   1   83 70 15 1     1   1   83 75 39 4    1   1   1
                                        L∞ ε = 2       85       84 79 48 3     1   1   84 82 70 20 1     1      80 73 55 24 4      1   1   84 80 48 2     1   1   83 77 51 9    1   1   1
                                        L∞ ε = 4       83       82 81 72 23 1      1   83 82 78 49 4     1      79 74 61 36 8      1   1   82 80 66 11 1      1   81 78 62 16 2     1   1
                                        L∞ ε = 8       79       79 78 75 58 6      1   79 78 76 60 14 1         75 70 59 39 14 3       1   79 77 66 23 2      1   78 76 66 32 3     1   1
                                       L∞ ε = 16       70       70 70 69 64 32 2       70 69 64 43 7     1      64 53 37 17 4      1   1   69 67 47 9     1   1   69 67 63 45 12 2      1
                                       L∞ ε = 32       54       53 52 50 39 11 1       53 49 35 9    1   1      40 28 13 5    1    1   1   49 38 15 2     1   1   52 50 44 29 8     2   1   0.8

                                       L2 ε = 150      86       80 50 3    1   1   1   84 77 32 2    1   1      80 70 42 9    1    1   1   80 48 3    1   1   1   83 71 28 2    1   1   1
                                       L2 ε = 300      85       82 72 20 1     1   1   84 81 64 9    1   1      82 76 60 24 4      1   1   83 72 22 1     1   1   83 76 45 5    1   1   1
                                       L2 ε = 600      84       83 80 55 5     1   1   84 83 77 41 2     1      82 80 72 49 12 1       1   83 81 60 6     1   1   83 78 57 11 1     1   1
                                      L2 ε = 1200      80       80 79 71 27 2      1   80 80 78 67 15 1         79 79 75 65 37 6       1   80 79 74 37 2      1   79 77 65 23 2     1   1




 Attack (adversarial training)
                                      L2 ε = 2400      76       76 75 73 55 7      1   76 76 75 72 47 3         75 75 74 69 57 25 3        76 75 74 61 13 1       75 73 67 39 5     1   1
                                      L2 ε = 4800      68       68 67 66 60 25 1       68 68 67 66 58 19        67 67 67 65 61 44 15       68 67 67 63 37 3       67 66 63 48 12 3      1




                                                                                                                                                                                                  Adversarial accuracy
                                                                                                                                                                                            0.6
                                    L1 ε = 9562.5      85       72 31 2    1   1   1   83 68 21 1    1   1      83 78 62 24 3      1   1   72 28 2    1   1   1   82 68 24 2    1   1   1
                                     L1 ε = 19125      85       78 50 6    1   1   1   83 76 42 3    1   1      84 81 73 45 8      1   1   79 51 6    1   1   1   83 73 34 3    1   1   1
                                     L1 ε = 38250      84       81 65 19 1     1   1   83 80 61 12 1     1      83 82 77 63 24 2       1   81 70 26 2     1   1   82 76 46 5    1   1   1
                                     L1 ε = 76500      83       81 73 39 3     1   1   82 80 71 31 2     1      82 82 80 73 48 8       1   81 75 51 8     1   1   81 76 56 11 1     1   1
                                    L1 ε = 153000      79       78 75 57 11 1      1   79 78 73 52 8     1      79 79 79 76 65 29 3        78 77 67 31 3      1   79 76 63 20 1     1   1
                                    L1 ε = 306000      76       75 72 61 25 2      1   76 75 72 59 20 2         76 76 76 75 72 58 18       75 74 71 55 12 1       75 72 65 31 3     1   1
                                    L1 ε = 612000      70       70 68 59 33 4      1   70 69 67 56 29 3         70 71 70 70 69 66 44       70 69 67 61 31 2       68 67 62 39 6     2   1
                                                                                                                                                                                            0.4

                                 JPEG ε = 0.03125      85       73 27 2    1   1   1   81 58 9   1   1   1      76 58 25 5    1    1   1   84 80 54 4     1   1   82 66 18 2    1   1   1
                                  JPEG ε = 0.0625      85       79 46 4    1   1   1   83 71 20 2    1   1      77 64 32 6    1    1   1   85 83 74 19 1      1   82 69 21 2    1   1   1
                                   JPEG ε = 0.125      85       82 67 16 1     1   1   83 78 44 4    1   1      79 70 45 13 2      1   1   84 84 81 57 2      1   82 73 33 2    1   1   1
                                    JPEG ε = 0.25      83       82 77 41 3     1   1   82 80 65 14 1     1      80 73 56 24 3      1   1   83 83 82 76 18 1       81 74 41 4    1   1   1
                                     JPEG ε = 0.5      80       79 77 64 18 1      1   79 78 73 42 4     1      78 74 63 41 10 2       1   80 80 79 78 63 2       79 75 54 9    1   1   1
                                      JPEG ε = 1       76       76 74 69 34 3      1   76 75 73 57 11 1         75 72 67 50 21 4       1   76 76 76 75 71 15      75 73 57 15 2     1   1
                                                                                                                                                                                            0.2
                                   Elastic ε = 0.25    86       65 17 2    1   1   1   78 48 7   1   1   1      77 59 28 6    1    1   1   65 18 2    1   1   1   84 76 41 3    1   1   1
                                    Elastic ε = 0.5    84       73 32 3    1   1   1   81 62 16 1    1   1      78 65 40 12 3      1   1   75 40 4    1   1   1   84 80 63 14 1     1   1
                                      Elastic ε = 1    85       76 44 6    1   1   1   81 68 25 2    1   1      76 67 44 17 4      1   1   79 56 12 1     1   1   84 82 77 49 4     1   1
                                      Elastic ε = 2    82       77 52 11 1     1   1   80 71 37 5    1   1      75 65 46 21 5      1   1   78 59 17 2     1   1   82 81 80 72 26 2      1
                                      Elastic ε = 4    80       74 52 12 2     1   1   77 68 33 4    1   1      67 55 34 15 3      1   1   72 44 9    1   1   1   79 79 78 77 68 11 1
                                      Elastic ε = 8    76       69 43 9    1   1   1   72 58 21 2    1   1      54 37 20 7    2    1   1   57 19 3    1   1   1   76 75 74 75 73 42 5
                                    Elastic ε = 16     74       62 30 5    1   1   1   66 42 10 1    1   1      42 24 9   3   1    1   1   39 8   1   1   1   1   73 72 71 70 69 45 14
                                                                                                                                                                                            0.0
                                                      ck                 L ε=
                                                                           ∞
                                                                         L ε=
                                                                           ∞
                                                                         L ε=
                                                                           ∞
                                                                       L ε 4
                                                                          ∞       =  1
                                                                                     2
                                                    ta                 L ε= 8
                                                                       L 2
                                                                       L =∞ ε ε 16
                                                                                =   32
                                                  at
                                                                         2
                                                                       L = 0
                                                                         2  ε 15
                                                                     L ε = 00
                                                                       2
                                                                     L = 00
                                                                       2
                                                                     L = 00ε 6
                                                                           ε 12   3
                                                            ∞     LL11
                                                                       2ε  ε 240
                                                                           =
                                                                         ε 56= 0
                                                                              9  48 00
                                              N o        L
                                                                   L = 2.5
                                                                     1   ε 19
                                                                   L = 125
                                                                     1
                                                                 L ε = 825
                                                                   1   ε 7 0
                                                                 L = 650
                                                                   1   ε 15 0
                                                                 L = 300       3
                                                             JP EG 1
                                                              JP ε =
                                                                 EG 0  ε 306 0
                                                               JP ε = .031= 061 00
                                                                                20  00
                                                                   EG 0 25
                                                                 JP ε = .062
                                                                     EG 0 5
                                                                   JP ε = .125
                                                                       EG 0       .
                                                                El asJP ε = 25
                                                                      ti
                                                                 El c ε
                                                                    as =  EG 0
                                                                        tic 0  ε  = .5
                                                                                     1
                                                                    El ε .25
                                                                       as =
                                                                    El tic 0.5
                                                                       as ε =
                                                                    El tic
                                                                       as ε = 1
                                                                    El tic
                                                                       a ε 2
                                                                  El stic =
                                                                     as ε 4
                                                                         tic =
                                                                             ε 8=  16
                                                                                                             Attack (evaluation)

                                              Figure 2. Evaluation accuracies of adversarial attacks (columns) against adversarially trained models (rows).


3.1. Experimental setup                                                                                                           momentum was 0.9, and weight decay was 5 × 10−6 .

Dataset and model.         We use the 100-class subset of                                                                         Adversarial training. We harden models against attacks
ImageNet-1K (Deng et al., 2009) containing classes whose                                                                          using adversarial training (Madry et al., 2017). To train
WordNet ID is a multiple of 10. We use the ResNet-50 (He                                                                          against attack A, for each mini-batch of training images, we
et al., 2016) architecture with standard 224×224 resolution                                                                       select target classes for each image uniformly at random
as implemented in torchvision. We believe this full                                                                               from the 99 incorrect classes. We generate adversarial im-
resolution is necessary for the elastic and JPEG attacks.                                                                         ages by applying the targeted attack A to the current model
                                                                                                                                  with ε chosen uniformly at random between 0 and εmax . Fi-
Training hyperparameters. We trained on machines with                                                                             nally, we update the model with a step of synchronized SGD
8 Nvidia V100 GPUs using standard data augmentation                                                                               using these adversarial images alone.
practices (He et al., 2016). Following best practices for
multi-GPU training (Goyal et al., 2017), we used synchro-                                                                         We list attack parameters used for training in Table 1. For
                                                                                                                                                                           ε
nized SGD for 90 epochs with a batch size of 32×8 and a                                                                           the PGD attack, we chose step size √steps   , motivated by
                                                                                                                                                                                   √
learning rate schedule in which the learning rate is “warmed                                                                      the fact that taking step size proportional to 1/ steps is
up” for 5 epochs and decayed at epochs 30, 60, and 80 by a                                                                        optimal for non-smooth convex functions (Nemirovski &
factor of 10. Our initial learning rate after warm-up was 0.1,                                                                    Yudin, 1978; 1983). Note that the greater number of PGD

## Page 4

Transfer of Adversarial Robustness Between Perturbation Types

  attack    optimization algorithm     ε or εmax values                 step size    steps (adversarial training)   steps (eval)
  L∞        PGD                        {2i | 0 ≤ i ≤ 5}                 √ε           10                             50
                                                                         steps
  L2        PGD                        {150 · 2i | 0 ≤ i ≤ 5}           √ε           10                             50
                                                                         steps
  L1        Frank-Wolfe                {9562.5 · 2i | 0 ≤ i ≤ 6}        N/A          10                             50
  JPEG      PGD                        {0.03125 · 2i | 0 ≤ i ≤ 5}       √ε           10                             50
                                                                         steps
  Elastic   PGD                        {0.25 · 2i | 0 ≤ i ≤ 6}          √ε           30                             100
                                                                         steps

                                Table 1. Attack parameters for adversarial training and evaluation


steps for elastic deformation is due to the greater difficulty     attack strength with ε. We illustrate this type of analysis
of its optimization problem, which we are not confident is         with the following two examples.
fully solved even with this greater number of steps.
                                                                   Robustness against elastic transfers poorly to the other
Attack hyperparameters. We evaluate our adversarially              attacks. In Figure 2, the accuracies of models adversari-
trained models on the (subsetted) ImageNet-1K validation           ally trained against elastic are higher against elastic than the
set against targeted attacks with target chosen uniformly          other attacks, meaning that for these values of ε, robustness
at random from among the 99 incorrect classes. We list             against elastic does not imply robustness against other at-
attack parameters for evaluation in Table 1. As suggested in       tacks. On the other hand, training against elastic with ε ≥ 4
(Carlini et al., 2019), we use more steps for evaluation than      generally increases accuracy against elastic with ε ≥ 4, but
for adversarial training to ensure PGD converges.                  decreases accuracy against all other attacks.
                                                                   Together, these imply that the lack of transfer we observe in
3.2. Results and analysis                                          Figure 2 is not an artifact of the specific values of ε we chose,
Using the results of our adversarial training and evaluation       but rather a broader effect at the level of perturbation types.
experiments in Figure 2, we draw the following conclusions.        In addition, this example shows that increasing robustness to
                                                                   larger perturbation sizes of a given type can hurt robustness
Choosing ε well is important. Because attack strength in-          to other perturbation types. This effect is only visible by
creases with the allowed perturbation magnitude ε, compar-         considering an appropriate range of ε and cannot be detected
ing robustness between different perturbation types requires       from a single value of ε alone.
a careful choice of ε for both attacks. First, we observe that
a range of ε yielding comparable attack strengths should be        L2 adversarial training is weakly better than L∞ . Com-
used for all attacks to avoid drawing misleading conclusions.      paring rows of Figure 2 corresponding to training against
We suggest the following principles for choosing this range,       L2 with ε ∈ {300, 600, 1200, 2400, 4800} with rows corre-
which we followed for the parameters in Table 1:                   sponding to training against L∞ with ε ∈ {1, 2, 4, 8, 16},
                                                                   we see that training against L2 yields slightly lower accu-
  1. Models adversarially trained against the minimum              racies against L∞ attacks and higher accuracies against all
     value of ε should have validation accuracy comparable         other attacks. Because this effect extends to all ε for which
     to that of a model trained on unattacked data.                training against L∞ is helpful, it does not depend on the
  2. Attacks with the maximum value of ε should substan-           relation between L∞ attack strength and ε. In fact, against
     tially reduce validation accuracy in adversarial training     the stronger half of our attacks, training against L2 with
     or perturb the images enough to confuse humans.               ε = 4800 gives comparable or better accuracy to training
                                                                   against L∞ with adaptive choice of ε. This provides some
To illustrate this point, we provide in Appendix B a subset        evidence that L2 is more effective to train against than L∞ .
of Figure 2 with ε ranges that differ in strength between
attacks; the (deliberately) biased ranges of ε chosen in this      4. Conclusion
subset cause the L1 and elastic attacks to be perceived as
stronger than our full results reveal.                             This work presents an empirical study of when and how
                                                                   much robustness transfers between different adversarial per-
Second, even if two attacks are evaluated on ranges of ε of
                                                                   turbation types. Our results on adversarial training and
comparable strength, the specific values of ε chosen within
                                                                   evaluation of 32 different attacks on a 100-class subset of
those ranges may be important. In our experiments, we
                                                                   ImageNet-1K highlight the importance of considering a di-
scaled ε geometrically for all attacks, but when interpreting
                                                                   verse range of perturbation sizes and types for assessing
our results, attack strength may not scale in the same way
                                                                   transfer between types, and we recommend this as a guide-
with ε for different attacks. As a result, we only draw
                                                                   line for evaluating adversarial robustness.
conclusions which are invariant to the precise scaling of

## Page 5

Transfer of Adversarial Robustness Between Perturbation Types

Acknowledgements                                                  Goyal, P., Dollár, P., Girshick, R., Noordhuis, P.,
                                                                   Wesolowski, L., Kyrola, A., Tulloch, A., Jia, Y., and He,
D. K. was supported by NSF Grant DGE-1656518. Y. S. was             K. Accurate, large minibatch SGD: Training Imagenet in
supported by a Junior Fellow award from the Simons Foun-           1 hour. arXiv preprint arXiv:1706.02677, 2017.
dation and NSF Grant DMS-1701654. D. K., Y. S., and
J. S. were supported by a grant from the Open Philanthropy        He, K., Zhang, X., Ren, S., and Sun, J. Identity mappings
Project.                                                            in deep residual networks. In European conference on
                                                                    computer vision, pp. 630–645. Springer, 2016.
References                                                        Jordan, M., Manoj, N., Goel, S., and Dimakis, A. G. Quan-
                                                                    tifying Perceptual Distortion of Adversarial Examples.
Athalye, A., Engstrom, L., Ilyas, A., and Kwok, K.
                                                                    arXiv e-prints, art. arXiv:1902.08265, Feb 2019.
  Synthesizing robust adversarial examples. CoRR,
  abs/1707.07397, 2017. URL http://arxiv.org/                     Madry, A., Makelov, A., Schmidt, L., Tsipras, D., and
  abs/1707.07397.                                                  Vladu, A. Towards deep learning models resistant to
                                                                   adversarial attacks. arXiv preprint arXiv:1706.06083,
Athalye, A., Carlini, N., and Wagner, D. Obfuscated                2017.
  gradients give a false sense of security: Circumvent-
  ing defenses to adversarial examples. arXiv preprint            Nemirovski, A. and Yudin, D. On Cezari’s convergence
  arXiv:1802.00420, 2018.                                           of the steepest descent method for approximating saddle
                                                                    point of convex-concave functions. In Soviet Math. Dokl,
Brown, T. B., Mané, D., Roy, A., Abadi, M., and Gilmer, J.         volume 19, pp. 258–269, 1978.
  Adversarial patch. CoRR, abs/1712.09665, 2017. URL              Nemirovski, A. and Yudin, D. Problem Complexity and
  http://arxiv.org/abs/1712.09665.                                 Method Efficiency in Optimization. Intersci. Ser. Discrete
                                                                    Math. Wiley, New York, 1983.
Carlini, N. and Wagner, D. Towards evaluating the robust-
  ness of neural networks. In 2017 IEEE Symposium on              Papernot, N., McDaniel, P., Wu, X., Jha, S., and Swami,
  Security and Privacy (SP), pp. 39–57. IEEE, 2017.                 A. Distillation as a defense to adversarial perturbations
                                                                    against deep neural networks. In 2016 IEEE Symposium
Carlini, N., Athalye, A., Papernot, N., Brendel, W., Rauber,        on Security and Privacy (SP), pp. 582–597. IEEE, 2016.
  J., Tsipras, D., Goodfellow, I. J., Madry, A., and Ku-
  rakin, A. On evaluating adversarial robustness. CoRR,           Sharif, M., Bhagavatula, S., Bauer, L., and Reiter, M. K. Ad-
  abs/1902.06705, 2019. URL http://arxiv.org/                       versarial generative nets: Neural network attacks on state-
  abs/1902.06705.                                                   of-the-art face recognition. CoRR, abs/1801.00349, 2018.
                                                                    URL http://arxiv.org/abs/1801.00349.
Chen, P.-Y., Sharma, Y., Zhang, H., Yi, J., and Hsieh, C.-        Sharma, Y. and Chen, P.-Y. Attacking the Madry Defense
  J. EAD: Elastic-net attacks to deep neural networks via           Model with L1 -based Adversarial Examples. arXiv e-
  adversarial examples. In Thirty-second AAAI conference            prints, art. arXiv:1710.10733, Oct 2017.
  on artificial intelligence, 2018.
                                                                  Shin, R. and Song, D. JPEG-resistant adversarial images.
Deng, J., Dong, W., Socher, R., Li, L.-J., Li, K., and Fei-Fei,     In NIPS 2017 Workshop on Machine Learning and Com-
  L. Imagenet: A large-scale hierarchical image database.           puter Security, 2017.
  In 2009 IEEE conference on computer vision and pattern
                                                                  Szegedy, C., Zaremba, W., Sutskever, I., Bruna, J., Erhan,
  recognition, pp. 248–255. IEEE, 2009.
                                                                    D., Goodfellow, I., and Fergus, R. Intriguing properties of
Engstrom, L., Tran, B., Tsipras, D., Schmidt, L., and               neural networks. arXiv preprint arXiv:1312.6199, 2013.
  Madry, A. A rotation and a translation suffice: Fool-           Tramèr, F. and Boneh, D. Adversarial Training and Ro-
  ing CNNs with simple transformations. arXiv preprint              bustness for Multiple Perturbations. arXiv e-prints, art.
  arXiv:1712.02779, 2017.                                           arXiv:1904.13000, Apr 2019.
Frank, M. and Wolfe, P. An algorithm for quadratic pro-           Xiao, C., Zhu, J.-Y., Li, B., He, W., Liu, M., and Song,
  gramming. Naval research logistics quarterly, 3(1-2):             D. Spatially transformed adversarial examples. arXiv
  95–110, 1956.                                                     preprint arXiv:1801.02612, 2018.
                                                                  Xie, C., Wu, Y., van der Maaten, L., Yuille, A., and He, K.
Goodfellow, I. J., Shlens, J., and Szegedy, C. Explain-
                                                                    Feature denoising for improving adversarial robustness.
  ing and harnessing adversarial examples. arXiv preprint
                                                                    arXiv preprint arXiv:1812.03411, 2018.
  arXiv:1412.6572, 2014.

## Page 6

Transfer of Adversarial Robustness Between Perturbation Types

A. Sample attacked images
In this appendix, we give more comprehensive sample out-
puts for our adversarial attacks. Figures 3 and 4 show sam-
ple attacked images for attacks with relatively large and
small ε in our range, respectively. Figure 5 shows exam-
ples of how attacked images can be influenced by different
types of adversarial training for defense models. In all cases,
the images were generated by running the specified attack
against an adversarially trained model with parameters spec-
ified in Table 1 for both evaluation and adversarial training.

B. Evaluation on a truncated ε range
In this appendix, we show in Figure 6 a subset of Figure 2
with a truncated range of ε. In particular, we omitted small
values of ε for L1 , elastic, and JPEG and large values of ε
for L∞ and L2 . The resulting accuracy grid gives several
misleading impressions, including:

  1. The L1 attack is stronger than L∞ , L2 , and JPEG.

  2. Training against the other attacks gives almost no ro-
     bustness against the elastic attack.

The full range of results in Figure 2 shows that these two
purported effects are artifacts of the incorrectly truncated
range of ε used in Figure 6. In particular:

  1. The additional smaller ε columns for the L1 attack in
     Figure 2 demonstrate its perceived strength in Figure 6
     is an artifact of incorrectly omitting these values.
  2. The additional smaller ε columns for the elastic attack
     in Figure 2 reveal that training against the other at-
     tacks is effective in defending against weak versions
     of the elastic attack, contrary to the impression given
     by Figure 6.


C. L1 Attack
We chose to use the Frank-Wolfe algorithm for optimizing
the L1 attack, as Projected Gradient Descent would require
projecting onto a truncated L1 ball, which is a complicated
operation. In contrast, Frank-Wolfe only requires optimiz-
ing linear functions g > x over a truncated L1 ball; this can
be done by sorting coordinates by the magnitude of g and
moving the top k coordinates to the boundary of their range
(with k chosen by binary search). This is detailed in Algo-
rithm 1.

## Page 7

Transfer of Adversarial Robustness Between Perturbation Types




           clean          L∞                L2                  L1             JPEG   elastic
                        ε = 32           ε = 4800           ε = 306000         ε=1    ε=8


black
swan




chain
mail




espresso
maker




manhole
cover




water
tower




orange




volcano



                           Figure 3. Strong attacks applied to sample images

## Page 8

Transfer of Adversarial Robustness Between Perturbation Types




           clean         L∞                L2                 L1               JPEG      elastic
                        ε=4              ε = 600           ε = 38250         ε = 0.125   ε=1


black
swan




chain
mail




espresso
maker




manhole
cover




water
tower




orange




volcano



                           Figure 4. Weak attacks applied to sample images

## Page 9

Transfer of Adversarial Robustness Between Perturbation Types




                           L2              L2                L1                  L1
  attack      clean                                                                          elastic ε = 4   elastic ε = 4
                        ε = 2400        ε = 2400         ε = 153000          ε = 153000
adversarial                L1                                L2                                  L2              L1
                                       elastic ε = 4                         elastic ε = 4
 training              ε = 153000                         ε = 2400                            ε = 2400       ε = 153000

  black
  swan



chain mail



 espresso
  maker



 manhole
  cover



  water
  tower



  orange




 volcano



                                    Figure 5. Transfer across attack types

## Page 10

Transfer of Adversarial Robustness Between Perturbation Types




                                                                                                                                                                                                                                        1.0
                                  Normal training     86           28       2       1       1    1           60 13           1        1    1               15      3      1       1       1   2    1   1   1   1   7    1   1   1   1


                                       L∞ ε = 1       85           83 68 14                 1    1           84 80 49                 4    1               43 12          2       1       1   70 15    1   1   1   39   4   1   1   1
                                       L∞ ε = 2       85           84 79 48                 3    1           84 82 70 20                   1               55 24          4       1       1   80 48    2   1   1   51   9   1   1   1
                                       L∞ ε = 4       83           82 81 72 23                   1           83 82 78 49                   4               61 36          8       1       1   80 66 11     1   1   62 16    2   1   1
                                       L∞ ε = 8       79           79 78 75 58                   6           79 78 76 60 14                                59 39 14               3       1   77 66 23     2   1   66 32    3   1   1
                                      L∞ ε = 16       70           70 70 69 64 32                            70 69 64 43                   7               37 17          4       1       1   67 47    9   1   1   63 45 12     2   1   0.8



                                      L2 ε = 150      86           80 50            3       1    1           84 77 32                 2    1               42      9      1       1       1   48   3   1   1   1   28   2   1   1   1
                                      L2 ε = 300      85           82 72 20                 1    1           84 81 64                 9    1               60 24          4       1       1   72 22    1   1   1   45   5   1   1   1
                                      L2 ε = 600      84           83 80 55                 5    1           84 83 77 41                   2               72 49 12               1       1   81 60    6   1   1   57 11    1   1   1




 Attack (adversarial training)
                                     L2 ε = 1200      80           80 79 71 27                   2           80 80 78 67 15                                75 65 37               6       1   79 74 37     2   1   65 23    2   1   1




                                                                                                                                                                                                                                              Adversarial accuracy
                                     L2 ε = 2400      76           76 75 73 55                   7           76 76 75 72 47                                74 69 57 25                    3   75 74 61 13      1   67 39    5   1   1   0.6



                                    L1 ε = 38250      84           81 65 19                 1    1           83 80 61 12                   1               77 63 24               2       1   70 26    2   1   1   46   5   1   1   1
                                    L1 ε = 76500      83           81 73 39                 3    1           82 80 71 31                   2               80 73 48               8       1   75 51    8   1   1   56 11    1   1   1
                                   L1 ε = 153000      79           78 75 57 11                   1           79 78 73 52                   8               79 76 65 29                    3   77 67 31     3   1   63 20    1   1   1
                                   L1 ε = 306000      76           75 72 61 25                   2           76 75 72 59 20                                76 75 72 58 18                     74 71 55 12      1   65 31    3   1   1
                                   L1 ε = 612000      70           70 68 59 33                   4           70 69 67 56 29                                70 70 69 66 44                     69 67 61 31      2   62 39    6   2   1   0.4


                                 JPEG ε = 0.0625      85           79 46            4       1    1           83 71 20                 2    1               32      6      1       1       1   83 74 19     1   1   21   2   1   1   1

                                  JPEG ε = 0.125      85           82 67 16                 1    1           83 78 44                 4    1               45 13          2       1       1   84 81 57     2   1   33   2   1   1   1

                                   JPEG ε = 0.25      83           82 77 41                 3    1           82 80 65 14                   1               56 24          3       1       1   83 82 76 18      1   41   4   1   1   1

                                    JPEG ε = 0.5      80           79 77 64 18                   1           79 78 73 42                   4               63 41 10               2       1   80 79 78 63      2   54   9   1   1   1

                                     JPEG ε = 1       76           76 74 69 34                   3           76 75 73 57 11                                67 50 21               4       1   76 76 75 71 15       57 15    2   1   1
                                                                                                                                                                                                                                        0.2


                                    Elastic ε = 1     85           76 44            6       1    1           81 68 25                 2    1               44 17          4       1       1   56 12    1   1   1   77 49    4   1   1

                                    Elastic ε = 2     82           77 52 11                 1    1           80 71 37                 5    1               46 21          5       1       1   59 17    2   1   1   80 72 26     2   1

                                    Elastic ε = 4     80           74 52 12                 2    1           77 68 33                 4    1               34 15          3       1       1   44   9   1   1   1   78 77 68 11      1

                                    Elastic ε = 8     76           69 43            9       1    1           72 58 21                 2    1               20      7      2       1       1   19   3   1   1   1   74 75 73 42      5

                                   Elastic ε = 16     74           62 30            5       1    1           66 42 10                 1    1               9       3      1       1       1   8    1   1   1   1   71 70 69 45 14
                                                                                                                                                                                                                                        0.0
                                                    ck             1    2       4       8       16       15  0   30  0   60  0    00      00           25  0    50 0     00      00   JP ε =
                                                                                                                                                                                        EG 0.
                                                                                                                                                                                                        00
                                                    ta         =        =       =       =    =                                   12   24           38      76        30      60      20JP ε = 25
                                                                                                                                                                                         EG 0.
                                                                                                                                                                                        JP ε = 5
                                                                                                                                                                                                     06
                                                                                                                                                                                                      12
                                                 at            ε   ε        ε       ε       ε            =       =       =   =       =                             15    30      61        EG 0.
                                                                                                                                                                                          JP =    ε 5
                                                                                                                                                                                              EG 0.5    2
                                              o            ∞
                                                           L   L
                                                                   ∞    ∞
                                                                        L
                                                                                ∞
                                                                                L       ∞
                                                                                                     ε       ε       ε       ε    ε                =       =    =        =       =       El         ε =  1
                                             N                                          L        L   2   L   2   L   2
                                                                                                                         2       2             ε       ε       ε     ε       ε           El as tic
                                                                                                                                                                                            as ε =
                                                                                                                                                                                         El c εti        1
                                                                                                                         L   L            L    1   L   1
                                                                                                                                                            1        1       1         EG
                                                                                                                                                                                            as
                                                                                                                                                                                         El c ε
                                                                                                                                                                                            as ti = 2 =
                                                                                                                                                           L    L        L              El tic
                                                                                                                                                                                          as ε =
                                                                                                                                                                                             tic   ε 8   4
                                                                                                                                                                                      JP             = 16

                                                                                                                                          Attack (evaluation)

Figure 6. Evaluation accuracies of adversarial attacks (columns) against adversarially trained models (rows) for a truncated ε range.

## Page 11

Transfer of Adversarial Robustness Between Perturbation Types




Algorithm 1 Pseudocode for the Frank-Wolfe algorithm for the L1 attack.
 1: Input: function f , initial input x ∈ [0, 1]d , L1 radius ρ, number of steps T .
 2: Output: approximate maximizer x̄ of f over the truncated L1 ball B1 (ρ; x) ∩ [0, 1]d centered at x.
 3:
 4: x(0) ← RandomInit(x)                                                                              . Random initialization
 5: for t = 1, . . . , T do
 6:     g ← ∇f (x(t−1) )                                                                                     . Obtain gradient
 7:     for k = 1, . . . , d do
 8:         sk ← index of the coordinate of g by with k th largest norm
 9:     end for
10:     Sk ← {s1 , . . . , sk }.
11:
12:     for i = 1, . . . , d do                                     . Compute move to boundary of [0, 1] for each coordinate.
13:         if gi > 0 then
14:              bi ← 1 − xi
15:         else
16:              bi ← −xi
17:         end if
18:     end forP
19:     Mk ← i∈Sk |bi |                                           . Compute L1 -perturbation of moving k largest coordinates.
20:     k ∗ ← max{k | Mk ≤ ρ}                                                      . Choose largest k satisfying L1 constraint.
21:     for i = 1, . . . , d do                                               . Compute x̂ maximizing g > x over the L1 ball.
22:         if i ∈ Sk∗ then
23:              x̂i ← xi + bi
24:         else if i = sk∗ +1 then
25:              x̂i ← xi + (ρ − Mk∗ ) sign(gi )
26:         else
27:              x̂i ← xi
28:         end if
29:     end for
30:     x(t) ← (1 − 1t )x(t−1) + 1t x̂                                                     . Average x̂ with previous iterates
31: end for
32: x̄ ← x(T )
