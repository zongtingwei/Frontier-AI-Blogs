# MuJoCo Physics Simulator Completes Its Open-Sourcing

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-05-23

After announcing its acquisition of MuJoCo and making it freely available in October 2021, the blog reported that the entire codebase had been released on GitHub. It highlighted complex mechanism modeling, readable, performant and portable code, extensibility, and detailed documentation. MuJoCo is a C library without dynamic memory allocation; the reported tests used an AMD Ryzen 9 5950X running Windows 10 and injected control noise into actuators. The near-term roadmap included batched multithreaded simulation, memory improvements for larger scenes, an incremental compiler, Unity rendering, and analytical and finite-differenced physics derivatives.

## Practical use

The release supported code review, customization, and community collaboration for robotics and physics simulation projects and helped readers assess planned performance improvements and features.

## Evidence and limitations

The blog does not provide the numerical benchmark results for the two common models, and its tests cover only the specified hardware, operating system, and testspeed setup. Python GIL limitations for batched multithreaded operations and the roadmap features remained to be addressed or implemented at the time.

[Source](https://deepmind.google/blog/open-sourcing-mujoco)
