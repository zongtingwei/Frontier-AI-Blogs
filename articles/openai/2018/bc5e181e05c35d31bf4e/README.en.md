# Learning Robotic Grasping through Domain Randomization and Autoregressive Generative Models

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/6ab53c7a2526aacf8ade23ed2a1992dcecbfacdf516a601315919f2d606c3ca3.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-04-03

The report examines whether grasping models trained only on nonrealistic simulated objects generalize: ShapeNet meshes are decomposed into convex parts and randomly combined and scaled to generate objects, producing a million-scene training set with 2,000 grasp attempts recorded per object, compared against realistic-shape meshes and mixed training sets. A convolutional network encodes depth images, an autoregressive model predicts a joint distribution over discrete grasp coordinates, beam search generates 20 candidates, and a separately trained hand-camera image scoring network selects the action; in MuJoCo, where success means lifting an object 30 centimeters, the complete model trained on randomized objects achieves 92% success on unseen YCB objects, the autoregressive model alone achieves 89%, and the top 20 candidates contain a successful grasp for 96% of test objects. A physical Fetch robot using only the autoregressive model and a single overhead depth image successfully grasps 24 of 30 unseen objects, or 80%; the main simulation results cover upright grasps, full six-dimensional grasping performs about 10% worse, and transparent objects, uneven density, and highly irregular shapes still cause failures.

## Practical use

The work offers a reference for reducing real-world grasp-data collection by comparing the roles of procedural object diversity, training scale, and realistic-shape data. Candidate coverage and final execution success can help distinguish bottlenecks in the grasp generator and scorer.

## Evidence and limitations

The 92% result comes from the complete two-stage model in simulation, whereas the 80% result comes from a physical trial with only 30 objects and a different model configuration, so they are not a direct comparison of the same system. Experiments mainly involve single objects and parallel-jaw grippers; cluttered scenes, tool use, and visual servoing remain future research directions.

[Source](https://arxiv.org/pdf/1710.06425)
