# Transferring Robotic Control from Simulation to a Physical Arm through Dynamics Randomization

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/a15cb24630a11218865027024ae2353f80f46d40371b42dccb2b24e9d00d62d8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-03-03

The report studies disk pushing with a seven-degree-of-freedom Fetch arm, randomizing 95 MuJoCo parameters including link masses, joint damping, disk friction, controller gains, action intervals, and observation noise while training with sparse binary rewards, hindsight experience replay, and recurrent deterministic policy gradients; an LSTM implicitly infers dynamics from state and action histories, only the training-time value network receives true simulation parameters, and the policy receives no physical-robot training before deployment. LSTM success rates are 0.91±0.03 in simulation and 0.89±0.06 on the physical robot across 28 physical trials, whereas a feedforward policy trained without randomization fails all 10 physical trials; fixing action intervals or removing observation noise reduces physical success to 0.29±0.11 and 0.25±0.12, respectively, indicating the role of delay and sensor-error modeling in this task. With altered contact conditions beneath the disk, LSTM success is 0.91±0.04, but validation covers only a limited range of pushing tasks, disk positions come from motion capture, and simulation and physical evaluation episodes last 100 and 200 steps respectively, so these results do not establish general visual manipulation capabilities.

## Practical use

The work provides a reference for sim-to-real experiments that compare recurrent and feedforward policies and separately ablate control delays, observation noise, and physical-parameter randomization. It also illustrates reporting simulation performance separately from limited physical trials.

## Evidence and limitations

Physical sample sizes are small and trial counts differ across models, with success defined as the disk ending within 7 centimeters of the target; training uses approximately 100 million samples and is therefore not low-data training. Transfer to broader tasks, visual inputs, or arbitrary unseen dynamics remains unverified.

[Source](https://arxiv.org/pdf/1710.06537)
