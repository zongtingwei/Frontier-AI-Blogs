# World Model SeedWorld Launch

Source: https://seed.bytedance.com/en/blog/world-model-seedworld-launch

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4xfa4my8vyskx.png)

**Today, we are officially launching SeedWorld.**

A world model must simulate not only how a world looks but also the underlying rules that govern it. These laws follow complex logic that traditional prompted world models struggle to represent accurately.

SeedWorld simulates worlds with high realism, natural, natively generated audio, and clear geometric structure. Beyond that, **SeedWorld explores a new Programmable World Model paradigm.** The model allows people to precisely control a digital world's spatial layout, object motion, camera viewpoints, and event logic, and this control can also be opened up as an interface for the next generation of world models.

Key features of SeedWorld include:

- **State-of-the-art world simulation:** SeedWorld generates realistic world scenes and renders them consistently from different viewpoints. From physical prediction to long-horizon simulation, SeedWorld surpasses the previous best results on several major public world-model benchmarks.
- **Precise control and interaction:** People can precisely define the rules that govern a world's scenes, control characters with a keyboard, mouse, or natural language, and drag objects to set their motion trajectories.
- **Robot task capability validated on physical robots:** A SeedWorld adapted to robotics serves as a realistic, interactive simulator. VLA policies trained inside it with reinforcement learning succeeded more often on real robots.

SeedWorld 1.0 Preview is now available to invited enterprise partners and will gradually expand access based on feedback. Click the links below to learn more about the SeedWorld 1.0 Preview model and join the waitlist.

Model page:  [https://seed.bytedance.com/seedworld](https://seed.bytedance.com/seedworld)


### **World building and interaction with SeedWorld: independent control over viewpoint, motion, and events**

With SeedWorld, you can sketch out a world from a single prompt or image, place 3D views, objects, and cameras in space and time, and decide when each element appears. SeedWorld brings the world to life: It renders scenes accurately from different viewpoints, recreates events and motion, simulates how the scene unfolds, and generates ambient sound, dialogue, and music in parallel.

SeedWorld supports a range of world-building and interaction features, and the viewpoint, motion, and events in a scene can all be controlled independently.

### **Create 4D worlds from 3D layouts**

SeedWorld can build worlds from images, videos, sketches, and 3D shapes. Given a 3D layout and motion trajectories, it can link multiple static scenes to create a 4D world that unfolds over time. In this example, a boy steps through a picture frame into one famous painting after another. Scenes once frozen on canvas become three-dimensional spaces that can be explored.

The model understands foreground and background, distance, and occlusion in an image, reconstructing a flat image as a scene with spatial depth.


### **Novel viewpoint generation and time control**

Given a video and a camera trajectory, SeedWorld can take you along the specified path through the world. Even from a novel viewpoint, it can generate a natural-looking view while keeping the dynamic scene consistent with the original world.

At the top is the input video; at the bottom, the camera moves behind the cats, and the model fills in the seaside scene that was not visible from the original viewpoint.


SeedWorld can go a step further by freezing the world at a chosen moment while the camera keeps moving, creating a bullet-time effect. For example, with time frozen as paint splashes through the air, you can still move the camera around the scene and view it from every angle.

SeedWorld holds the scene still in time while rendering it faithfully from novel viewpoints.


### **Flexible real-time interaction and a responsive world**

Within the same interaction, SeedWorld can respond to continuous keyboard and mouse operations as well as natural-language instructions. For example, you can first use the keyboard to move a character across a tabletop, and once it reaches a teacup, instruct it in one sentence to grab the tea bag string and climb to the rim of the cup.

In a single continuous interaction, the keyboard controls the character's movement while a text instruction triggers the climb.


**People can also select an object on screen and drag to draw its motion path.** In the example below, we define only the egg's rolling path. As it rolls across the table, the cat's gaze and front paws follow along. SeedWorld infers all of these responses from the scene.

The blue curve is the path the user dragged within the frame.


### **Maintaining physics, memory, and audio-visual consistency during interaction**

In actual interaction, the user only needs to specify one action, and SeedWorld can simulate physical phenomena such as gravity, inertia, and collisions on its own, inferring how the action affects the surrounding environment. For example, when a ball lands on a trampoline, the trampoline mat sinks upon the impact, and its deformation, in turn, affects the ball's rebound.

When the ball falls, the trampoline mat sinks under its weight. The mat then springs back, launching the ball into the air again.


During long interactions, SeedWorld still remembers objects that have temporarily left the field of view. In the following example, three doors lead to three distinctly different worlds. The camera travels back and forth among a golden mountain forest, a snow-capped mountain village, and a red-maple courtyard, but the scenery behind each door remains consistent with the first encounter.

During long interactions, the world stays consistent.


In real-time interaction, beyond keeping the visuals consistent across space and time, SeedWorld also natively supports joint generation of video, ambient sound, character dialogue, and music. In the dinner gathering scene below, the camera switches between speakers; the characters' expressions and lip movements change with the dialogue, while the ambient background sound remains consistent throughout.

Speech and ambient sound in a multi-person dialogue scene.


To further quantify SeedWorld's world-building and interaction capabilities, we evaluated the model on five public benchmarks covering physical prediction, audio-visual physics, camera control, interactive navigation, and long-horizon simulation. SeedWorld 1.0 Preview surpassed the previous best published results across all benchmarks.

![remote-media-1798559327907.png](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4xfa4my8vsb6s.png)

Data as of December 15, 2026. Scores are reported in each benchmark's original units.


### **Applying SeedWorld: from content creation to embodied AI**

With SeedWorld, creators can more easily bring their ideas to life in fields such as design, gaming, and AR, and explore entirely new content formats.

Using SeedWorld to create a gaming scene. More application cases are available on the SeedWorld model page.


Beyond inspiring content creation, SeedWorld can also improve robot performance in real-world settings. We ran experiments to measure the extent to which SeedWorld improves success rates on physical robot tasks.

Using SeedWorld to simulate a robot making coffee.


We used SeedWorld to optimize the VLA policy. After the VLA selected an action, SeedWorld predicted how the environment would change, and the VLA used that prediction to choose its next move. After accumulating multi-step interaction trajectories, we optimized the VLA through reinforcement learning. On physical robots, the RL-trained policies outperformed the starting policy, with success rates rising steadily as training scaled from 1× to 64×.

![](https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/user-upload/4xfa4my8w6qsp.png)

In-model reinforcement-learning scale versus physical robot task success rate. The horizontal axis is RL scale compute, shown on a logarithmic scale. The dashed line marks the physical robot success rate of the starting policy.


In the future, we will continue to improve SeedWorld’s simulation fidelity and control precision while reducing interaction latency, so that every action will be reflected on screen immediately and accurately. We look forward to seeing the worlds you build.
