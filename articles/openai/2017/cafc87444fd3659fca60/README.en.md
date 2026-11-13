# Sim-to-Real Transfer of Robotic Control with Dynamics Randomization

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-10-18

Addressing the sim-to-real gap caused by imperfect simulator modeling, the abstract proposes randomizing simulator dynamics during training so policies adapt to varied dynamics, including conditions that visibly deviate from training. The approach is validated on a physical robotic arm in an object-pushing task: a policy trained only in simulation could still push objects from random initial configurations to target positions after deployment, with comparable performance. The authors also report robustness to large calibration errors.

## Practical use

Offers experimental ideas for reducing physical robot training needs, designing simulator dynamics perturbations, and testing transfer robustness.

## Evidence and limitations

Validation is limited to an arm-based object-pushing task. The abstract gives no success rates, error ranges, or randomization parameters, so results cannot be directly generalized to other robots or complex manipulation tasks.

[Source](https://openai.com/index/sim-to-real-transfer-of-robotic-control-with-dynamics-randomization)
