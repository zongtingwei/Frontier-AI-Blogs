# Faster physics in Python

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-06-28

OpenAI open-sourced mujoco-py 1.50.1.0, Python 3 bindings for the MuJoCo physics engine supporting all MuJoCo 1.50 features such as the improved contact solver. The new version improves batch simulation throughput via OpenMP data parallelism and direct memory access through Cython/NumPy, with the MjSimPool interface delivering a 400% speedup over the previous implementation and remaining about 180% faster than an approach optimized with Python multiprocessing. It also supports headless GPU rendering for texture randomization (roughly 40x faster than CPU rendering, generating hundreds of synthetic images per second) and allows porting MuJoCo's HTC Vive VR example to Python without C++ code.

## Practical use

Useful for batch parallel simulation, GPU-accelerated synthetic image generation via domain randomization, and quickly getting started with MuJoCo simulation and rendering using the MjSim class or lower-level interfaces; the repository includes examples such as simpool.py, disco_fetch.py, and mjvive.py.

## Evidence and limitations

Performance figures come from OpenAI's reported benchmarks in the blog; VR support is experimental and requires an HTC Vive headset. The article dates from the MuJoCo 1.50 era, so statements reflect that version.

[Source](https://openai.com/index/faster-physics-in-python)
