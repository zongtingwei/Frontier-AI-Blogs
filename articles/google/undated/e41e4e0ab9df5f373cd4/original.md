# Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders

Source: https://arxiv.org/pdf/1704.01279

## Page 1

Neural Audio Synthesis of Musical Notes
                                                                     with WaveNet Autoencoders


                                              Jesse Engel* 1 Cinjon Resnick* 1 Adam Roberts 1 Sander Dieleman 2 Douglas Eck 1
                                                                   Karen Simonyan 2 Mohammad Norouzi 1


                                                              Abstract                               perhaps because of them, synthesizers have had a pro-




arXiv:1704.01279v1 [cs.LG] 5 Apr 2017
                                                                                                     found effect on the course of music and culture in the
                                            Generative models in vision have seen rapid
                                                                                                     past half century (Punk, 2014).
                                            progress due to algorithmic improvements
                                            and the availability of high-quality image               In this paper, we outline a data-driven approach to
                                            datasets. In this paper, we offer contribu-              audio synthesis. Rather than specifying a specific ar-
                                            tions in both these areas to enable similar              rangement of oscillators or an algorithm for sample
                                            progress in audio modeling. First, we de-                playback, such as in FM Synthesis or Granular Synthe-
                                            tail a powerful new WaveNet-style autoen-                sis (Chowning, 1973; Xenakis, 1971), we show that it is
                                            coder model that conditions an autoregres-               possible to generate new types of expressive and real-
                                            sive decoder on temporal codes learned from              istic instrument sounds with a neural network model.
                                            the raw audio waveform. Second, we intro-                Further, we show that this model can learn a seman-
                                            duce NSynth, a large-scale and high-quality              tically meaningful hidden representation that can be
                                            dataset of musical notes that is an order                used as a high-level control signal for manipulating
                                            of magnitude larger than comparable pub-                 tone, timbre, and dynamics during playback.
                                            lic datasets. Using NSynth, we demonstrate
                                                                                                     Explicitly, our two contributions to advance the state
                                            improved qualitative and quantitative perfor-
                                                                                                     of generative audio modeling are:
                                            mance of the WaveNet autoencoder over a
                                            well-tuned spectral autoencoder baseline. Fi-
                                            nally, we show that the model learns a mani-               • A WaveNet-style autoencoder that learns tempo-
                                            fold of embeddings that allows for morphing                  ral hidden codes to effectively capture longer term
                                            between instruments, meaningfully interpo-                   structure without external conditioning.
                                            lating in timbre to create new types of sounds
                                            that are realistic and expressive.                         • NSynth: a large-scale dataset for exploring neural
                                                                                                         audio synthesis of musical notes.

                                        1. Introduction                                              The primary motivation for our novel autoencoder
                                                                                                     structure follows from the recent advances in autore-
                                        Audio synthesis is important for a large range of ap-        gressive models like WaveNet (van den Oord et al.,
                                        plications including text-to-speech (TTS) systems and        2016a) and SampleRNN (Mehri et al., 2016). They
                                        music generation. Audio generation algorithms, know          have proven to be effective at modeling short and
                                        as vocoders in TTS and synthesizers in music, respond        medium scale (∼500ms) signals, but rely on external
                                        to higher-level control signals to create fine-grained au-   conditioning for longer-term dependencies. Our au-
                                        dio waveforms. Synthesizers have a long history of be-       toencoder removes the need for that external condi-
                                        ing hand-designed instruments, accepting control sig-        tioning. It consists of a WaveNet-like encoder that
                                        nals such as ‘pitch’, ‘velocity’, and filter parameters      infers hidden embeddings distributed in time and a
                                        to shape the tone, timbre, and dynamics of a sound           WaveNet decoder that uses those embeddings to effec-
                                        (Pinch et al., 2009). In spite of their limitations, or      tively reconstruct the original audio. This structure
                                           *
                                             Equal contribution 1 Google Brain, Mountain View,       allows the size of an embedding to scale with the size
                                        California, USA. Work done while Cinjon Resnick was          of the input and encode over much longer time scales.
                                        a member of the Google Brain Residency Program
                                        2
                                          DeepMind, London, England. Correspondence to: Jesse        Recent breakthroughs in generative modeling of im-
                                        Engel <jesseengel@google.com>.                               ages (Kingma & Welling, 2013; Goodfellow et al., 2014;
                                                                                                     van den Oord et al., 2016b) have been predicated on

## Page 2

Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders




Figure 1. Models considered in this paper. For both models, we optionally condition on pitch by concatenating the hidden
embedding with a one-hot pitch representation. 1a. Baseline spectral autoencoder: Each block represents a nonlinear
2-D convolution with stride (s), kernel size (k), and channels (#). 1b. The WaveNet autoencoder: Downsampling in the
encoder occurs only in the average pooling layer. The embeddings are distributed in time and upsampled with nearest
neighbor interpolation to the original resolution before biasing each layer of the decoder. ‘NC’ indicates non-causal
convolution. ‘1x1’ indicates a 1-D convolution with kernel size 1. See Section 2.1 for further details.


the availability of high-quality and large-scale datasets     learned space of embeddings. For qualitative evalua-
such as MNIST (LeCun et al., 1998), SVHN (Netzer              tion, download audio files for all examples mentioned
et al., 2011), CIFAR (Krizhevsky & Hinton, 2009) and          in this paper here. Despite our best efforts to convey
ImageNet (Deng et al., 2009). While generative mod-           analysis in plots, listening to the samples is essential
els are notoriously hard to evaluate (Theis et al., 2015),    to understanding this paper and we strongly encourage
these datasets provide a common test bed for consis-          the reader to listen along as they read.
tent qualitative and quantitative evaluation, such as
with the use of the Inception score (Salimans et al.,         2. Models
2016).
                                                              2.1. WaveNet Autoencoder
We recognized the need for an audio dataset that was
as approachable as those in the image domain. Audio           WaveNet (van den Oord et al., 2016a) is a powerful
signals found in the wild contain multi-scale dependen-       generative approach to probabilistic modeling of raw
cies that prove particularly difficult to model (Raffel,      audio. In this section we describe our novel WaveNet
2016; Bertin-Mahieux et al., 2011; King et al., 2008;         autoencoder structure. The primary motivation for
Thickstun et al., 2016), leading many previous efforts        this approach is to attain consistent long-term struc-
at data-driven audio synthesis to focus on more con-          ture without external conditioning. A secondary moti-
strained domains such as texture synthesis or training        vation is to use the learned encodings for applications
small parametric models (Sarroff & Casey, 2014; Mc-           such as meaningful audio interpolation.
Dermott et al., 2009).
                                                              Recalling the original WaveNet architecture described
Inspired by the large, high-quality image datasets,           in (van den Oord et al., 2016a), at each step a stack
NSynth is an order of magnitude larger than compa-            of dilated convolutions predicts the next sample of au-
rable public datasets (Humphrey, 2016). It consists of        dio from a fixed-size input of prior sample values. The
∼300k four-second annotated notes sampled at 16kHz            joint probability of the audio x is factorized as a prod-
from ∼1k harmonic musical instruments.                        uct of conditional probabilities:
After introducing the models and describing the
dataset, we evaluate the performance of the WaveNet
autoencoder over a baseline convolutional autoencoder                                N
model trained on spectrograms. We examine the tasks                         p(x) =
                                                                                     Y
                                                                                           p(xi |x1 , ..., xN −1 )
of reconstruction and interpolation, and analyze the                                 i=1

## Page 3

Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders

Unconditional generation from this model manifests         additionally explore models that condition on global
as “babbling” due to the lack of longer term structure     attributes by utilizing a one-hot pitch embedding.
(Listen: CAUTION, VERY LOUD! (ex1, ex2, ex3,
                                                           The WaveNet decoder model is similar to that pre-
ex4)). However, (van den Oord et al., 2016a) showed
                                                           sented in (van den Oord et al., 2016a). We condition it
in the context of speech that long-range structure can
                                                           by biasing every layer with a different linear projection
be enforced by conditioning on temporally aligned lin-
                                                           of the temporal embeddings. Since the decoder does
guistic features.
                                                           not downsample anywhere in the network, we upsam-
Our autoencoder removes the need for that external         ple the temporal encodings to the original audio rate
conditioning. It works by taking raw audio waveform        with nearest neighbor interpolation. As in the original
as input from which the encoder produces an embed-         design, we quantize our input audio using 8-bit mu-law
ding Z = f (x). Next, we causally shift the same input     encoding and predict each output step with a softmax
and feed it into the decoder, which reproduces the in-     over the resulting 256 values.
put waveform. The joint probablity is now:
                                                           This WaveNet autoencoder is a deep and expressive
                                                           network, but has the trade-off of being limited in tem-
                   N
                   Y                                       poral context to the chunk-size of the training audio.
          p(x) =         p(xi |x1 , ..., xN −1 , f (x))    While this is sufficient for consistently encoding the
                   i=1                                     identity of a sound and interpolating among many
                                                           sounds, achieving larger context would be better and
We could parameterize Z as a latent variable p(Z|x)        is an area of ongoing research.
that we would have to marginalize over (Gulrajani
et al., 2016), but in practice we have found this to       2.2. Baseline: Spectral Autoencoder
be less effective. As discussed in (Chen et al., 2016),
this may be due to the decoder being so powerful that      As a point of comparison, we set out to create a
it can ignore the latent variables unless they encode a    straightforward yet strong baseline for the our neural
much larger context that’s otherwise inaccessible.         audio synthesis experiments. Inspired by image mod-
                                                           els (Vincent et al., 2010), we explore convolutional au-
Note that the decoder could completely ignore the de-      toencoder structures with a bottleneck that forces the
terministic encoding and degenerate to a standard un-      model to find a compressed representation for an entire
conditioned WaveNet. However, because the encoding         note. Figure 1a shows a block diagram of our baseline
is a strong signal for the supervised output, the model    architecture. The convolutional encoder and decoder
learns to utilize it.                                      are each 10 layers deep with 2x2 strides and 4x4 ker-
During inference, the decoder autoregressively gener-      nels. Every layer is followed by a leaky-ReLU (0.1)
ates a single output sample at a time conditioned on       nonlinearity and batch normalization (Ioffe & Szegedy,
an embedding and a starting palette of zeros. The em-      2015). The number of channels grows from 128 to 1024
bedding can be inferred deterministically from audio       before a linear fully-connected layer creates a single
or drawn from other points in the embedding space,         19841 dimensional hidden vector (Z) to match that of
e.g. through interpolation or analogy (White, 2016).       the WaveNet autoencoder.

Figure 1b depicts the model architecture in more de-       Given the simplicity of the architecture, we examined
tail. The temporal encoder model is a 30-layer nonlin-     a range of input representations. Using the raw wave-
ear residual network of dilated convolutions followed      form as input with a mean-squared error (MSE) cost
by 1x1 convolutions. Each convolution has 128 chan-        proved difficult to train and highlighted the inade-
nels and precedes a ReLU nonlinearity. The output          quacy of the independent Gaussian assumption. Spec-
feed into another 1x1 convolution before downsam-          tral representations such as the real and imaginary
pling with average pooling to get the encoding Z. We       components of the Fast Fourier Transform (FFT) fared
call it a ‘temporal encoding’ because the result is a      better, but suffered from low perceptual quality de-
sequence of hidden codes with separate dimensions for      spite achieving low MSE cost. We found that training
time and channel. The time resolution depends on the       on the log magnitude of the power spectra, peak nor-
stride of the pooling. We tune the stride, keeping total   malized to be between 0 and 1, correlated better with
size of the embedding constant (∼32x compression).         perceptual distortion.
In the trade-off between temporal resolution and em-       We also explored several representations of phase, in-
bedding expressivity, we find a sweet spot at a stride
of 512 (32ms) with 16 dimensions per timestep, yield-         1
                                                                This size was aligned with a WaveNet autoencoder
ing a 125x16 embedding for each NSynth note. We            that had a pooling stride of 1024 and a 62x32 embedding.

## Page 4

Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders

cluding instantaneous frequency and circular normal          producing all 88 pitches in this range, resulting in an
cost functions (see Appendix), but in each case in-          average of 65.4 pitches per instrument. Furthermore,
dependently estimating phase and magnitude led to            the commercial sample packs occasionally contain du-
poor sample quality due to phase errors. We find a           plicate sounds across multiple velocities, leaving an av-
large improvement by estimating only the magnitude           erage of 4.75 unique velocities per pitch.
and using a well established iterative technique to re-
construct the phase (Griffin & Lim, 1984). To get the        3.2. Annotations
best results, we used a large FFT size (1024) relative
to the hop size (256) and ran the algorithm for 1000         We also annotated each of the notes with three addi-
iterations. As a final heuristic, we weighted the MSE        tional pieces of information based on a combination of
loss, starting at 10 for 0Hz and decreasing linearly to      human evaluation and heuristic algorithms:
1 at 4000Hz and above. At the expense of some preci-
sion in timbre, this created more phase coherence for          • Source: The method of sound production for the
the fundamentals of notes, where errors in the linear            note’s instrument. This can be one of ‘acoustic’
spectrum lead to a larger relative error in frequency.           or ‘electronic’ for instruments that were recorded
                                                                 from acoustic or electronic instruments, respec-
2.3. Training                                                    tively, or ‘synthetic’ for synthesized instruments.

We train all models with stochastic gradient descent           • Family: The high-level family of which the note’s
with an Adam optimizer (Kingma & Ba, 2014). The                  instrument is a member. Each instrument is a
baseline models commonly use a learning rate of 1e-4,            member of exactly one family. See Appendix for
while the WaveNet models use a schedule, starting at             the complete list.
2e-4 and descending to 6e-5, 2e-5, and 6e-6 at itera-
tions 120k, 180k, and 240k respectively. The baseline          • Qualities: Sonic qualities of the note. See Ap-
models train asynchronously for 1800k iterations with            pendix for the complete list of classes and their
a batch size of 8. The WaveNet models train syn-                 co-occurrences. Each note is annotated with zero
chronously for 250k iterations with a batch size of 32.          or more qualities.

3. The NSynth Dataset                                        3.2.1. Availability

To evaluate our WaveNet autoencoder model, we                The full NSynth dataset is available for download at
wanted an audio dataset that let us explore the learned      https://magenta.tensorflow.org/datasets/nsynth
embeddings. Musical notes are an ideal setting for this      as TFRecord files split into training and holdout sets.
study as we hypothesize that the embeddings will cap-        Each note is represented by a serialized TensorFlow
ture structure such as pitch, dynamics, and timbre.          Example protocol buffer containing the note and
While several smaller datasets currently exist (Goto         annotations. Details of the format can be found in
et al., 2003; Romani Picas et al., 2015), deep networks      the README.
train better on abundant, high-quality data, motivat-
ing the development of a new dataset.                        4. Evaluation

3.1. A Dataset of Musical Notes                              We evaluate and analyze our models on the tasks
                                                             of note reconstruction, instrument interpolation, and
NSynth consists of 306 043 musical notes, each with          pitch interpolation.
a unique pitch, timbre, and envelope. For 1006 in-
                                                             Audio is notoriously hard to represent visually. Mag-
struments from commercial sample libraries, we gen-
                                                             nitude spectrograms capture many aspects of a signal
erated four second, monophonic 16kHz audio snippets,
                                                             for analytics, but two spectrograms that appear very
referred to as notes, by ranging over every pitch of a
                                                             similar to the eye can correspond to audio that sound
standard MIDI piano (21-108) as well as five different
                                                             drastically different due to phase differences. We have
velocities2 (25, 50, 75, 100, 127). The note was held
                                                             included supplemental audio examples of every plot
for the first three seconds and allowed to decay for
                                                             and encourage the reader to listen along as they read.
the final second. Some instruments are not capable of
                                                             That said, in our analysis we present examples as plots
   2
    MIDI velocity is similar to volume control and they      of the constant-q transform (CQT) (Brown, 1991),
have a direct relationship. For physical intuition, higher   which is useful because it is shift invariant to changes
velocity corresponds to pressing a piano key harder.         in the fundamental frequency. In this way, the struc-

## Page 5

Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders




Figure 2. Reconstructions of notes from three different instruments. Each note is displayed as a ”Rainbowgram”, a CQT
spectrogram with intensity of lines proportional to the log magnitude of the power spectrum and color given by the
derivative of the phase. Time is on the horizontal axis and frequency on the vertical axis. See Section 4.1 for details.
(Listen: Glockenspiel (O, W, B), Electric Piano (O, W, B), Flugelhorn (O, W, B))


ture and envelope of the overtone series (higher har-         fer to these instantaneous frequency colored spectro-
monics) determines the dynamics and timbre of a note,         grams as ”Rainbowgrams” due to their tendency to
regardless of its base frequency. However, due to the         form rainbows as the instantaneous frequencies mod-
logarithmic binning of frequencies, transient noise-like      ulate up and down.
impulses appear as rainbow “pyramidal spikes” rather
than straight broadband lines. We display CQTs with           4.1. Reconstruction
a pitch range of 24-96 (C2-C8), hop size of 256, 40 bins
per octave, and a filter scale of 0.8.                        Figure 2 displays rainbowgrams for notes from 3 differ-
                                                              ent instruments in the holdout set, where the original
As phase plays such an essential part in sample qual-         notes are on the first column and the model recon-
ity, we have attempted to show both magnitude and             structions are on the second and third columns. Each
phase on the same plot. The intensity of lines is             note has a similar structure with some noise on onset, a
proportional to the log magnitude of the power spec-          fundamental frequency with a series of harmonics, and
trum while the color is given by the derivative of the        a decay. For all the WaveNet models, there is a slight
unrolled phase (‘instantaneous frequency’) (Boashash,         built-in distortion due to the compression of the mu-
1992). We display the derivative of the phase because         law encoding. It is a minor effect for many samples,
it creates a solid continuous line for a harmonic of          but is more pronounced for lower frequencies. Using
a consistent frequency. We can understand this be-            different representations without this distortion is an
cause if the instantaneous frequency of a harmonic            ongoing area of research.
(fharm ) and an FFT bin (fbin ) are not exactly equal,
each timestep will introduce a constant phase shift,          While each rainbowgram matches the general contour
                       hopsize
∆φ = (fbin − fharm ) samplerate . We affectionately re-       of the original note, we can hear a pronounced differ-
                                                              ence in sample quality that we can ascribe to certain

## Page 6

Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders




Figure 3. Rainbowgrams of linear interpolations between three different notes from instruments in the holdout set. For the
original rainbowgrams, the raw audio is linearly mixed. For the models, samples are generated from linear interpolations
in embedding space. See Section 4.2 for details.(Listen: Original (B, BF, F, FO, O, OB), WaveNet (B, BF, F, FO, O,
OB), Baseline (B, BF, F, FO, O, OB))


features. For the Glockenspiel, we can see that the            structure to model the distortion, but has a slight wa-
WaveNet autoencoder reproduces the magnitude and               vering of the instantaneous frequency of some harmon-
phase of the fundamental (solid blue stripe, (A)), and         ics, as seen in the color change in harmonic stripes
also the noise on attack (vertical rainbow spike (B)).         (G). In contrast, the baseline lacks the structure in
There is a slight error in the fundamental as it starts        phase to maintain the punchy character of the original
a little high and quickly descends to the correct pitch        note, and produces a duller sound that is slightly out
(C). In contrast, the baseline has a more percussive,          of tune. This is represented in the less brightly colored
multitonal sound, similar to a bell or gong. The fun-          harmonics due to phase noise (H).
damental is still present, but so are other frequencies,
                                                               The flugelhorn displays perhaps the starkest difference
and the phases estimated from the Griffin-Lim proce-
                                                               between the two models. The sound combines rich
dure are noisy as indicated by the blurred horizontal
                                                               harmonics (many lines), non-tonal wind and lip noise
rainbow texture (D).
                                                               (background color), and vibrato - oscillation of pitch
The electric piano has a more clearly defined harmonic         that results in a corresponding rainbow of color in all
series (the horizontal rainbow solid lines, (E)) and a         of the harmonics. While the WaveNet autoencoder
noise on the beginning and end of the note (verti-             does not replicate the exact trace of the vibrato (I), it
cal rainbow spikes, (F)). Listening to the sound, we           creates a very similar rainbowgram with oscillations in
hear that it is slightly distorted, which promotes these       the instantaneous frequency at all levels synced across
upper harmonics. Both the WaveNet autoencoder                  the harmonics (J). This results in a rich and natural
and the baseline produce rainbowgrams with similar             sounding reconstruction with all three aspects of the
shapes to the original, but with different types of phase      original sound. The baseline, by comparison, is un-
artifacts. The WaveNet model has sufficient phase              able to model such structure. It creates a more or less

## Page 7

Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders

correct harmonic series, but the phase has lots of ran-      realistically than the baseline, so it is no surprise that
dom perturbations. Visually this shows up as colors          it also learns a manifold of codes that yield more per-
which are faded and speckled with rainbow noise (K),         ceptually interesting reconstructions.
which contrasts with the bright colors of the original
                                                             For example, in the interpolated note between the bass
and WaveNet examples. Acoustically, this manifests
                                                             and flute (Figure 3, column 2), we can hear and see
as an unappealing buzzing sound laid over an inexpres-
                                                             that both the baseline and WaveNet models blend the
sive and consistent series of harmonics. The WaveNet
                                                             harmonic structure of the two instruments while im-
model also produces a few inaudible discontinuities vi-
                                                             posing the amplitude envelope of the bass note onto
sually evidenced by the vertical rainbow spikes (L).
                                                             the upper harmonics of the flute note. However, the
                                                             WaveNet model goes beyond this to create a dynamic
4.1.1. Quantitative Comparison
                                                             mixing of the overtones in time, even jumping to a
Inspired by the use of the Inception Score for images        higher harmonic at the end of the note (A). This sound
(Salimans et al., 2016), we train a multi-task classifi-     captures expressive aspects of the timbre and dynam-
cation network to perform a quantitative comparison          ics of both the bass and flute, but is distinctly separate
of the model reconstructions by predicting pitch and         from either original note. This contrasts with the in-
quality labels on the NSynth dataset (details in the         terpolation in audio space, where the dynamics and
Appendix). The network configuration is the same as          timbre of the two notes is independent. The baseline
the baseline encoder and testing is done on reconstruc-      model also introduces phase distortion similar to those
tions of a randomly chosen subset of 4096 examples           in the reconstructions of the bass and flute.
from the held-out set.
                                                             We see this phenomenon again in the interpolation be-
                                                             tween flute and organ (Figure 3, column 4). Both
Table 1. Classification accuracy of a deep nonlinear pitch   models also seem to create new harmonic structure,
and quality classifier on reconstructions of a test set.     rather than just overlay the original harmonics. The
                                                             WaveNet model adds additional harmonics as well as a
                              Pitch    Quality
                                                             sub-harmonic to the original flute note, all while pre-
        Original Audio       91.6%      90.1%                serving phase relationships (B). The resulting sound
        WaveNet Recon        79.6%      88.9%                has the breathiness of a flute, with the upper frequency
        Baseline Recon       46.9%      85.2%                modulation of an organ. By contrast, the lack of phase
                                                             structure in the baseline leads to a new harmonic yet
The results in Table 1 confirm our qualititive obser-        dull sound lacking a unique character.
vation that the WaveNet reconstructions are of supe-         The WaveNet model additionally has a tendency to
rior quality. The classifier is ∼70% more successful         exaggerate amplitude modulation behavior, while the
at extracting pitch from the reconstructed WaveNet           baseline suppresses it. If we examine the original or-
samples than the baseline and several points higher          gan sound (Figure 3, column 5), we can see a subtle
for predicting quality information, giving an accuracy       modulation signified by the blue harmonics periodi-
roughly equal to the original audio.                         cally fading to black (C). The baseline model misses
                                                             this behavior completely as it is washed out. Con-
4.2. Interpolation in Timbre and Dynamics                    versely, the WaveNet model amplifies the behavior,
Given the limited factors of variation in the dataset,       adding in new harmonics not present in the original
we know that a successful embedding space (Z) should         note and modulating all the harmonics. This is seen
span the range of timbre and dynamics in its recon-          in the figure by four vertical black stripes that align
structions. In Figure 3, we show reconstructions from        with the four modulations of the original signal (D).
linear interpolations (0.5:0.5) in the Z space among
three different instruments and additionally compare         4.3. Entanglement of Pitch and Timbre
these to interpolations in the original audio space. The     By conditioning on pitch during training, we hypothe-
latter are simple super-positions of the individual in-      size that we should be able to generate multiple pitches
struments’ rainbowgrams. This is perceptually equiv-         from a single Z vector that preserve the identity of
alent to the two instruments being played at the same        timbre and dynamics. Our initial attempts were un-
time.                                                        successful, as it seems our models had learned to ignore
In contrast, we find that the generative models fuse         the conditioning variable. We investigate this further
aspects of the instruments. As we saw in Section 4.1,        with classification and correlation studies.
the WaveNet autoencoder models the data much more

## Page 8

Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders




Figure 4. Conditioning on pitch. These rainbowgrams are reconstructions of a single electric piano note from the holdout
set. They were synthesized with the baseline model (128 hidden dimensions). By holding Z constant and conditioning on
different pitches, we can play two octaves of a C major chord from a single embedding. The original pitch (MIDI C60) is
dashed in white for comparison. See Section 4.3.1 for details. (Listen: -12, -8, -5, 0, +4, +7, +12)



                                                              Table 2. Classification accuracy (in percentage) of a linear
                                                              pitch classifier trained on learned embeddings. The decou-
                                                              pling of pitch and embedding becomes more pronounced
                                                              at smaller embedding sizes as shown by the larger relative
                                                              decrease in classification accuracy.

                                                                              Z      No Pitch      Pitch     Relative
                                                                             Size     Cond.        Cond.     Change
                                                               WaveNet       1984       58.1        40.5       -30.4
                                                               Baseline      1984       63.8        55.2       -13.5
                                                               Baseline      1024       57.4        42.1       -26.7
                                                               Baseline       512       63.2        21.8       -65.5
                                                               Baseline       256       57.7        21.0       -63.6
                                                               Baseline       128       58.2        21.2       -63.6
                                                               Baseline       64        59.8        15.2       -74.6




                                                              baseline and WaveNet models decrease in classification
                                                              accuracy by 13-30% when adding pitch conditioning
                                                              during training. This is indicative a reduced presence
                                                              of pitch information in the latent code and thus a de-
Figure 5. Correlation of embeddings across pitch for three    coupling of pitch and timbre information. Further,
different instruments and the average across all instru-      as the total embedding size decreases below 512, the
ments. These embeddings were taken from a WaveNet             accuracy drop becomes much more pronounced, reach-
model trained without pitch conditioning.
                                                              ing a 75% relative decrease. This is likely due to the
                                                              greater expressivity of larger embeddings, where there
                                                              is less to be gained from utilizing the pitch condition-
                                                              ing. However, as the embedding size decreases, so too
4.3.1. Pitch Classification from Z
                                                              does reconstruction quality. This is more pronounced
One way to study the entanglement of pitch and Z              for the WaveNet models, which have farther to fall in
is to consider the pitch classification accuracy from         terms of sample quality.
embeddings. If training with pitch conditioning dis-
                                                              As a proof of principle, we find that for a baseline
entangles the representation of pitch and timbre, then
                                                              model with an embedding size of 128, we are able
we would expect a linear pitch classifier trained on
                                                              to successfully balance reconstruction quality and re-
the embeddings to drop in accuracy. To test this, we
                                                              sponse to conditioning. Figure 4 demonstrates two
train a series of baseline autoencoder models with dif-
                                                              octaves of a C major chord created from a single em-
ferent embedding sizes, both with and without pitch
                                                              bedding of an electric piano note, but conditioned on
conditioning. For each model, we then train a logistic
                                                              different pitches. The resulting harmonic structure of
regression pitch classifier on its embeddings and test
                                                              the original note is only partially preserved across the
on a random sample of 4096 held-out embeddings.
                                                              range. As we shift the pitch upwards, a sub-harmonic
The first two rows of Table 2 demonstrate that the            emerges (A) such that the pitch +12 note is similar to

## Page 9

Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders




Figure 6. Temporal embeddings for three different instruments. The different colors represent the 16 different dimensions
of the embeddings for 125 timesteps (each 32ms). Note that the embedding have a contour similar to the magnitude
contour of the original note and decay close to zero when there is no sound. With this in mind, they can be thought of
as a ”driving function” for a nonlinear oscillator / infinite impulse response filter.


the original except that the harmonics of the octave          alize in time. The model has only ever seen single
are accentuated in amplitude. This aligns with our            notes with sound that lasts for up to three seconds,
pitch classification results, where we find that pitches      and yet Figure 7 demonstrates that it can success-
are most commonly confused with those one octave              fully reconstruct both a whole series of notes, as well
away (see Appendix). These errors can account for as          as notes played for longer than three seconds. While
much as 20% absolute classification error.                    the WaveNet autoencoder adds more harmonics to the
                                                              original timbre of the organ instrument, it follows the
4.3.2. Z Correlation across Pitch                             fundamental frequency as it plays up two octaves of a
                                                              C major arpeggio, back down a G dominant arrpeggio,
We can gain further insight into the relationship be-
                                                              and holds for several seconds on the base note. The
tween timbre and pitch by examining the correlation
                                                              fact that it has never seen a transition between two
of WaveNet embeddings among pitches for a given in-
                                                              notes is clear, as the fundamental frequency actually
strument. Figure 5 shows correlations for several in-
                                                              glissandos smoothly between new notes.
struments across their entire 88 note range at velocity
127. We see that each instrument has a unique par-
titioning into two or more registers over which notes         5. Conclusion and Future Directions
of different pitches have similar embeddings. Even the
                                                              In this paper, we have introduced a WaveNet autoen-
average over all instruments shows a broad distinction
                                                              coder model that captures long term structure without
between high and low registers. On reflection, this is
                                                              the need for external conditioning and demonstrated
unsurprising as the timbre and dynamics of an instru-
                                                              its effectiveness on the new NSynth dataset for gener-
ment can vary dramatically across its range.
                                                              ative modeling of audio.
4.4. Generalization of Temporal Encodings                     The WaveNet autoencoder that we describe is a pow-
                                                              erful representation for which there remain multiple
The WaveNet autoencoder model has some unique                 avenues of exploration. It builds upon the fine-grained
properties that allow it to generalize to situations not      local understanding of the original WaveNet work and
in the dataset. Since the model learns embeddings             provides access to a useful hidden space. However,
that bias an autoregressive decoder, they effectively         due to memory constraints, it is unable to fully cap-
act as a ”driving function” for a nonlinear oscillator /      ture global context. Overcoming this limitation is an
infinite impulse response filter. This is made clear by       important open problem.
Figure 6, where the embeddings follow a magnitude
contour similar to that of the rainbowgrams of their          NSynth was inspired by image recognition datasets
corresponding sounds in Figures 2 and 3.                      that have been core to recent progress in deep learn-
                                                              ing. Similar to how many image datasets focus on
Further, much like a spectrogram, the embeddings              a single object per example, NSynth hones in on a
only capture a local context. This lets them gener-

## Page 10

Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders




Figure 7. Rainbowgrams of a series of notes reconstructed by the WaveNet autoencoder. The model was never trained on
more than one note at a time or on clips longer than four seconds, but it does a fair job of reconstructing this ten-second
long scale. (Listen: Original, Reconstruction)


single note. Indeed, much modern music production              Boashash, Boualem. Estimating and interpreting the
employs such a factorization, using MIDI for note se-            instantaneous frequency of a signal. i. fundamentals.
quences and software synthesizers for timbre. Note-              Proceedings of the IEEE, 80(4):520–538, 1992.
to-note dependencies can be partly restored by pass-
ing sequence-level timbre and dynamics information to          Brown, Judith C. Calculation of a constant q spectral
the note-level synthesizer. While not perfect, this fac-         transform. The Journal of the Acoustical Society of
torization is based on the physics of many instruments           America, 89(1):425–434, 1991.
and is surprisingly effective.                                 Chen, Xi, Kingma, Diederik P., Salimans, Tim,
We encourage the broader community to use NSynth                 Duan, Yan, Dhariwal, Prafulla, Schulman, John,
as a benchmark and entry point into audio machine                Sutskever, Ilya, and Abbeel, Pieter. Variational
learning. We also view NSynth as a building block for            lossy autoencoder. CoRR, abs/1611.02731, 2016.
future datasets and envision a high-quality multi-note           URL http://arxiv.org/abs/1611.02731.
dataset for tasks like generation and transcription that       Chowning, John M. The synthesis of complex audio
involve learning complex language-like dependencies.             spectra by means of frequency modulation. Jour-
                                                                 nal of the audio engineering society, 21(7):526–534,
References                                                       1973.
Bertin-Mahieux, Thierry, Ellis, Daniel PW, Whitman,            Deng, J., Dong, W., Socher, R., Li, L.-J., Li, K., and
  Brian, and Lamere, Paul. The million song dataset.             Fei-Fei, L. ImageNet: A Large-Scale Hierarchical
  In ISMIR, volume 2, pp. 10, 2011.                              Image Database. In CVPR09, 2009.
                                                               Goodfellow, Ian, Pouget-Abadie, Jean, Mirza, Mehdi,
Bishop, Christopher M. Pattern Recognition and Ma-              Xu, Bing, Warde-Farley, David, Ozair, Sherjil,
  chine Learning (Information Science and Statistics).          Courville, Aaron, and Bengio, Yoshua. Generative
  Springer-Verlag New York, Inc., Secaucus, NJ, USA,            adversarial nets. In Advances in neural information
  2006. ISBN 0387310738.                                        processing systems, pp. 2672–2680, 2014.

## Page 11

Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders

Goto, Masataka, Hashiguchi, Hiroki, Nishimura,           Netzer, Yuval, Wang, Tao, Coates, Adam, Bissacco,
 Takuichi, and Oka, Ryuichi. Rwc music database:           Alessandro, Wu, Bo, and Ng, Andrew Y. Reading
 Music genre database and musical instrument sound         digits in natural images with unsupervised feature
 database. 2003.                                           learning. In NIPS workshop on deep learning and
                                                           unsupervised feature learning, volume 2011, pp. 5,
Griffin, Daniel and Lim, Jae. Signal estimation from       2011.
  modified short-time fourier transform. IEEE Trans-
  actions on Acoustics, Speech, and Signal Processing,   Pinch, Trevor J, Trocco, Frank, and Pinch, TJ. Analog
  32(2):236–243, 1984.                                     days: The invention and impact of the Moog synthe-
                                                           sizer. Harvard University Press, 2009.
Gulrajani, Ishaan, Kumar, Kundan, Ahmed, Faruk,
 Taiga, Adrien Ali, Visin, Francesco, Vázquez,          Punk, Daft. Giorgio by morodor, 2014. URL https:
 David, and Courville, Aaron C. Pixelvae: A la-            //www.youtube.com/watch?v=zhl-Cs1-sG4.
 tent variable model for natural images. CoRR,
 abs/1611.05013, 2016. URL http://arxiv.org/             Raffel, Colin. Learning-Based Methods for Compar-
 abs/1611.05013.                                           ing Sequences, with Applications to Audio-to-MIDI
                                                           Alignment and Matching. PhD thesis, COLUMBIA
Humphrey, Eric J. Minst, a collection of musical           UNIVERSITY, 2016.
 sound datasets, 2016. URL https://github.com/
 ejhumphrey/minst-dataset/.                              Romani Picas, Oriol, Parra Rodriguez, Hector, Dabiri,
                                                           Dara, Tokuda, Hiroshi, Hariya, Wataru, Oishi, Koji,
Ioffe, Sergey and Szegedy, Christian. Batch normaliza-     and Serra, Xavier. A real-time system for measuring
  tion: Accelerating deep network training by reduc-       sound goodness in instrumental sounds. In Audio
  ing internal covariate shift. CoRR, abs/1502.03167,      Engineering Society Convention 138. Audio Engi-
  2015. URL http://arxiv.org/abs/1502.03167.               neering Society, 2015.

King, Simon, Clark, Robert AJ, Mayo, Catherine,          Salimans, Tim, Goodfellow, Ian J., Zaremba, Wo-
  and Karaiskos, Vasilis. The blizzard challenge 2008.     jciech, Cheung, Vicki, Radford, Alec, and Chen,
  2008.                                                    Xi. Improved techniques for training gans. CoRR,
                                                           abs/1606.03498, 2016. URL http://arxiv.org/
Kingma, Diederik P. and Ba, Jimmy.      Adam:              abs/1606.03498.
  A method for stochastic optimization. CoRR,
  abs/1412.6980, 2014. URL http://arxiv.org/             Sarroff, Andy M and Casey, Michael A. Musical audio
  abs/1412.6980.                                           synthesis using autoencoding neural nets. In ICMC,
                                                           2014.
Kingma, Diederik P and Welling, Max. Auto-encoding
  variational bayes. arXiv preprint arXiv:1312.6114,     Theis, Lucas, Oord, Aäron van den, and Bethge,
  2013.                                                    Matthias. A note on the evaluation of generative
                                                           models. arXiv preprint arXiv:1511.01844, 2015.
Krizhevsky, Alex and Hinton, Geoffrey. Learning mul-
  tiple layers of features from tiny images. 2009.       Thickstun, John, Harchaoui, Zaid, and Kakade, Sham.
                                                           Learning features of music from scratch. In preprint,
LeCun, Yann, Cortes, Corinna, and Burges, Christo-         https: // arxiv. org/ abs/ 1611. 09827 , 2016.
  pher JC. The mnist database of handwritten digits,
  1998.                                                  van den Oord, Aäron, Dieleman, Sander, Zen,
                                                           Heiga, Simonyan, Karen, Vinyals, Oriol, Graves,
McDermott, Josh H, Oxenham, Andrew J, and Si-              Alex, Kalchbrenner, Nal, Senior, Andrew W., and
 moncelli, Eero P. Sound texture synthesis via fil-        Kavukcuoglu, Koray. Wavenet: A generative model
 ter statistics. In Applications of Signal Processing      for raw audio. CoRR, abs/1609.03499, 2016a. URL
 to Audio and Acoustics, 2009. WASPAA’09. IEEE             http://arxiv.org/abs/1609.03499.
 Workshop on, pp. 297–300. IEEE, 2009.
                                                         van den Oord, Aäron, Kalchbrenner, Nal, and
Mehri, Soroush, Kumar, Kundan, Gulrajani, Ishaan,          Kavukcuoglu, Koray. Pixel recurrent neural net-
 Kumar, Rithesh, Jain, Shubham, Sotelo, Jose,              works. CoRR, abs/1601.06759, 2016b. URL http:
 Courville, Aaron C., and Bengio, Yoshua. Sam-             //arxiv.org/abs/1601.06759.
 plernn: An unconditional end-to-end neural audio
 generation model. CoRR, abs/1612.07837, 2016.           Vincent, Pascal, Larochelle, Hugo, Lajoie, Isabelle,
 URL http://arxiv.org/abs/1612.07837.                      Bengio, Yoshua, and Manzagol, Pierre-Antoine.

## Page 12

Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders

  Stacked denoising autoencoders: Learning useful
  representations in a deep network with a local de-
  noising criterion. Journal of Machine Learning Re-
  search, 11(Dec):3371–3408, 2010.
White, Tom. Sampling generative networks: Notes on
 a few effective techniques. CoRR, abs/1609.04468,
 2016. URL http://arxiv.org/abs/1609.04468.
Xenakis, Iannis. Formalized music. 1971.

## Page 13

Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders


Appendices                                                     also include filter envelopes as well as dynamic
                                                               envelopes.
                                                             • Percussive: A loud non-harmonic sound at note
A. Phase Representation for the
                                                               onset.
   Baseline Model
                                                             • Reverb: Room acoustics that were not able to
We explored several audio representations for our base-
                                                               be removed from the original sample.
line model. Each representation uses an MSE cost and
always includes the magnitude of the STFT spectro-           • Tempo-Synced: Rhythmic modulation of the
gram. We found that training on the peak-normalized            sound to a fixed tempo.
log magnitude of the power spectra correlated better
with perceptual distortion. When using phase in teh
objective, we regress on the phase angle. We can as-       C. Details of Pitch and Quality
sume a circular normal distribution (Bishop, 2006) for        Classifier
the phase with a log likelihood loss proportional to
cos(π ∗ (x − x̂)). Figure 8 shows CQT spectrograms         We train a multi-task classification model to do pitch
of reconstructions of a trumpet sound from models          and quality tag classification on the entire NSynth
trained on each input representation. We also include      dataset. We use the the encoder structure from the
audio of each reconstruction, which is essential listen-   baseline model with the exception that there is no bot-
ing to hear the improvement of the perceptual weight-      tleneck (see Figure 10). We use a softmax-crossentropy
ing.                                                       loss for the pitch labels as they are mutually exclusive
                                                           and a sigmoid-crossentropy loss for the quality tags as
B. Description of Quality Tags                             they are not. Note that since the architecture uses
                                                           only magnitude spectra, it cannot take advantage of
We provide quality annotations for the 10 different        the improved phase coherence of the WaveNet sam-
note qualities described below. None of the tags are       ples.
mutually exclusive by definition except for Bright and
Dark. However, it is possible for a note to be neither
Bright nor Dark.

  • Bright: A large amount of high frequency con-
    tent and strong upper harmonics.

  • Dark: A distinct lack of high frequency content,
    giving a muted and bassy sound. Also sometimes
    described as ’Warm’.

  • Distortion: Waveshaping that produces a dis-
    tinctive crunchy sound and presence of many har-
    monics. Sometimes paired with non-harmonic
    noise.

  • Fast Decay: Amplitude envelope of all harmon-
    ics decays substantially before the ’note-off’ point
    at 3 seconds.

  • Long Release: Amplitude envelope decays
    slowly after the ’note-off’ point, sometimes still
    present at the end of the sample at 4 seconds.

  • Multiphonic: Presence of overtone frequencies
    related to more than one fundamental frequency.

  • Non-Linear Envelope: Modulation of the
    sound with a distinct envelope behavior different
    than the monotonic decrease of the note. Can

## Page 14

Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders




Table 3. Instrument annotations. Instruments are labeled with both a source and a family. The source denotes how
each instrument’s notes are generated: acoustic instrument, electronic instrument, or by software synthesis. The family
denotes a high-level class for each instrument.
                                                       Source
                                Family          Acoust Electr       Synth       Total
                                Bass            200       8387      60 368     68 955
                                Brass           13 760    70        0          13 830
                                Flute           6572      70        2816        9458
                                Guitar          13 343    16 805    5275       35 423
                                Keyboard        8508      42 709    3838       55 055
                                Mallet          27 722    5581      1763       35 066
                                Organ           176       36 401    0          36 577
                                Reed            14 262    76        528        14 866
                                String          20 510    84        0          20 594
                                Synth Lead      0         0         5501        5501
                                Vocal           3925      140       6688       10 753
                                Total           108 978   110 224   86 777    306 043




Figure 8. Reconstructions from baseline models trained with different phase representations. For Griffin-Lim, only the
magnitude is modeled, and an 1000 iterations of an iterative technique is used to estimate the phase. (Listen: Original,
Griffin-Lim Perceptual Weighting, Griffin-Lim, Phase Derivative, Phase)

## Page 15

Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders




Table 4. Co-occurrence probabilities and marginal frequencies of quality annotations. Both are presented as percentages.




                                                                                            Long Release                   Nonlinear Env                            Tempo-Synced
                                                                Distortion    Fast Decay                    Multiphonic                     Percussive
                                              Bright    Dark                                                                                              Reverb
                             Quality

                             Dark            0.0




             Co-occurrence
                             Distortion      25.9      2.5
                             Fast Decay      10.0      7.5     8.1
                             Long Release    9.0       5.2     9.8           0.0
                             Multiphonic     6.0       1.5     5.4           2.8           6.9
                             Nonlinear Env   8.5       1.4     6.6           2.1           6.7             8.6
                             Percussive      6.2       5.1     3.0           52.0           0.8            2.4            0.9
                             Reverb          6.6       8.9     0.3           13.0          13.7            0.7            3.5              12.4
                             Tempo-Synced    2.4       1.8     5.2           0.4           6.4             9.3            2.3              1.5           0.0
                             Frequency       13.5      11.0    17.0          14.7          8.5             3.4            3.2              10.2          16.8      1.8




Figure 9. Confusion matrix for linear pitch classification model trained on embeddings from a WaveNet autoencoder. The
prodominant error is predicting the wrong octave (being off by 12 tones). Training with pitch conditioning reduces the
classifer accuracy.

## Page 16

Neural Audio Synthesis of Musical Notes with WaveNet Autoencoders




Figure 10. Model architecture for pitch and quality classification. Like the baseline encoder, each convolution layer is
followed by batch normalization and a Leaky-ReLU (0.1 off-slope).
