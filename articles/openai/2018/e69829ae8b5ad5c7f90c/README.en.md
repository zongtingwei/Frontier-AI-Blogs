# OpenAI Multi-Goal Reinforcement Learning: Robotics Environments and DDPG+HER Benchmarks

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/9a57fe95cd695f357ae0b298042fc2d5c7f7af1b916af046e3af5f681e0947fc.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-03-10

OpenAI's 2018 technical report introduces a MuJoCo continuous-control suite integrated into OpenAI Gym, comprising four tasks for the 7-degree-of-freedom Fetch arm—FetchReach, FetchPush, FetchSlide, and FetchPickAndPlace—and four for the 24-joint Shadow Dexterous Hand—HandReach, HandManipulateBlock, HandManipulateEgg, and HandManipulatePen—with rotation-only, full-goal, and other difficulty variants; all tasks use sparse binary rewards and dictionary entries such as desired_goal and achieved_goal, while the new gym.GoalEnv interface exposes reward recomputation to support HER-style goal substitution. Benchmarks compare DDPG and DDPG+HER under sparse and dense rewards: all configurations solve FetchReach, DDPG+HER substantially outperforms DDPG on the remaining Fetch and hand tasks, sparse rewards with HER perform best, and plain DDPG often fails to learn effective hand-task policies; training uses 19 CPU cores on one machine, with 50 epochs, approximately 4.75 million steps, for Fetch tasks and HandReach, and 200 epochs, approximately 38 million steps, for the other hand-manipulation tasks, reporting median test success rates and interquartile ranges across five random seeds. The report's second part proposes research questions on automatic hindsight-goal generation, unbiased HER, combining HER with hierarchical RL, multi-step returns, and target-network update frequency, and identifies HandManipulatePen as particularly difficult and not fully solved even by HER.

## Practical use

The report supplies a ready-to-use standard environment suite, a goal-based API with reward recomputation and FlattenDictWrapper compatibility, complete hyperparameters, and benchmark curves for reproducing experiments and testing new algorithms. Its open questions also provide starting points for multi-goal RL and HER research.

## Evidence and limitations

All experiments use MuJoCo simulation, with no transfer to real robots, and the environments and OpenAI Baselines implementations reflect their 2018 state. The report warns that FetchReach is so simple that even some flawed implementations can succeed, making it insufficient as a sole basis for conclusions, while HandManipulatePen remained unsolved in the reported experiments.

[Source](https://arxiv.org/pdf/1802.09464)
