# Interaction Networks for Learning about Objects, Relations and Physics

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/e284689154610a66e6bee2ebe7b641210ef4858483c7d67aa93e168834d3a807.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2016-12-01

The report presents the interaction network (IN), which represents a system as a graph with attributed nodes (objects) and edges (relations), uses a relation model φR to predict each interaction's effect, aggregates these and applies an object model φO to predict next-step dynamics, with an optional φA to infer abstract properties such as potential energy. The model was trained and evaluated on three 2D domains simulated by a physics engine: n-body gravity (trained on 6 bodies, tested on 3/6/12), bouncing balls in a box (trained on 6 balls, tested on 3/6/9), and a string of spring-mass particles with rigid-body circle collisions (trained on 15 particles with one end fixed, tested with varying counts and fixings). Data came from 2000 scenarios of 1000 steps each, sampling 1 million training pairs, with fR a 4-layer 150-unit MLP and fO a 1-layer 100-unit MLP trained with Adam. One-step test MSE was far below constant-velocity baselines, flat MLP baselines, and IN variants without interactions (n-body 0.25 vs 79/76, balls 0.0020, string 0.0011); training on single-step prediction alone allowed rolling out thousands of visually plausible steps, the model generalized automatically to systems with more or fewer objects, and energy estimation clearly beat the MLP baseline (n-body MSE 1.4 vs 19). The authors claim it is the first general-purpose learnable physics engine.

## Practical use

A classic technical reference for combining graph neural networks with object-centric physics simulation: how to explicitly model object relations via graph-structured input, achieve combinatorial generalization over varying object and relation counts through function sharing, and use concrete stabilization tricks for long rollouts such as noise injection and L2 regularization effect matrices.

## Evidence and limitations

All results are based on 2D simulation data from a custom physics engine with artificially set parameter ranges, not real observations or image inputs; n-body and collision systems are chaotic, so long rollouts accumulate small errors and are only visually plausible rather than accurate to ground truth. The model requires relations as explicit input with no perception front-end, and the report notes future work such as pruning negligible interactions for large-scale systems.

[Source](https://arxiv.org/pdf/1612.00222)
