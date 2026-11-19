# Neural Scene Representation and Rendering: A Technical Report on the Generative Query Network (GQN)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/c2a36522973e336dc5e066f478c9ae705486ae6f747f56c1e64d270965fce767.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-06-15

The Generative Query Network (GQN) framework combines a representation network that aggregates a few 2D images taken from different viewpoints into a scene representation vector with a generative network that uses a recurrent latent variable model to predict the scene from a queried viewpoint; the two networks are trained end-to-end with variational approximation to maximize the likelihood of real query-viewpoint images. Experiments were all conducted in synthetic 3D environments: in multi-object rooms, training on fewer than 5 images per scene, a 256-dimensional representation rendered unseen scenes accurately from arbitrary viewpoints and learned an approximate 3D renderer without explicitly specifying perspective, occlusion, or lighting rules, exhibiting viewpoint-invariant clustering, compositional generalization (it could reconstruct red-ball combinations never seen in training, but about 30%–50% of samples mistakenly generated red cylinders), attribute factorization, and 'scene algebra'. In a Jaco robotic arm reaching task, pretraining GQN and then training an A3C policy on its representations required roughly one quarter as many environment interactions to reach convergence-level control performance as learning directly from raw pixels; in maze experiments, the model accurately predicted top-down maze views after aggregating multi-viewpoint observations, with uncertainty nearly vanishing after about 5 observations. Training ran for 2 million steps on 4 NVidia K80 GPUs with roughly 9:1 train/test splits per dataset; train and test losses closely matched, which the authors argue rules out overfitting.

## Practical use

Useful for understanding an early systematic work on unsupervised scene representation learning: it includes analysis of how three representation network architectures (pyramid/tower/pool) differ in factorization and generalization, ELBO derivations and pseudocode, quantification methods for Bayesian surprise/Predicted Information Gain and ideas for using them in active exploration, and open datasets at github.com/deepmind/gqn-datasets for reproduction or comparison.

## Evidence and limitations

All experiments were limited to synthetic environments (MuJoCo/DeepMind Lab renders); the report itself cites the need for controlled analysis, lack of real datasets, and limits of generative modeling on current hardware. The learned representations are no longer directly human-interpretable; the 'pool' architecture's aggregation plateaus when context images exceed 30, generalization to strongly out-of-distribution scenes (e.g., walls far taller than seen in training) fails, and the model is sensitive to noise unseen in training; the RL efficiency comparison is only between the Jaco arm task and an A3C baseline, and learning from raw pixels could in some hyperparameter settings achieve slightly higher final performance than using GQN representations.

[Source](https://storage.googleapis.com/deepmind-media/papers/Neural_Scene_Representation_and_Rendering_preprint.pdf)
