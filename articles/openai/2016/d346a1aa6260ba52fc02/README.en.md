# Universe

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-12-05

OpenAI released Universe, a platform that lets AI agents use any program by observing screen pixels via VNC remote desktop and outputting keyboard and mouse actions, converting any program into a Gym environment without access to internals or source code. The initial release included about 1,000 environments: Atari games, 1,000 Flash games (100 with reward functions), and the Mini World of Bits benchmark of 80 browser tasks, with hundreds supporting reinforcement learning. Infrastructure written in Go (a batch VNC client) can drive roughly 20 environments in parallel per process at 60 fps with about 100ms latency; in validation, the universe-starter-agent reached a Pong score of +17 (out of 21) after about an hour of training, exceeding the human -11 on the same version.

## Practical use

Useful for building and running general AI training environments: after installing Docker and the universe Python library, users can launch environment runtimes (VNC port 5900, WebSocket port 15900) and train with the official starter agent or self-written TensorFlow/Theano agents, or attach a VNC client to watch or co-operate with agents. Researchers can also reference its Flash game score extraction via CNN-based OCR and its behavior cloning approach using recorded VNC traffic as human demonstrations.

## Evidence and limitations

This is historical content from around 2016; the described setup, environments, and code reflect that era and may not work today. The blog acknowledges full Universe exceeded the technical capability of the time: browser tasks posed hard exploration problems requiring behavior cloning from human demonstrations, and agents had to handle fluctuating action and observation latency in real time. Performance figures are officially self-reported, and the Pong result is based on a specific 4x frame-skip version.

[Source](https://openai.com/index/universe)
