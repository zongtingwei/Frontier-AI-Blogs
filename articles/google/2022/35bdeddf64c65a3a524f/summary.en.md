---
article_id: 35bdeddf64c65a3a524f
source_content_hash: 5d0d8697b314c60c6a82b9ac90fb7cc5169051b57317d03b8b5329d5c60b0adc
source_summary_hash: a1c37a0455d3797ba302b158d5b99ffe64730244eb6c81368badd70b25f7770b
generated_at: '2026-11-16T11:12:20+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Today, we’re thrilled to report that open sourcing is complete and
  the entire codebase
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:20+00:00'
  input_hash: b9af94e3675435c7b9a6ac9168e1e5d67aea3708314caf7c8ecaf3b639eb6460
---

# MuJoCo Physics Simulator Completes Its Open-Sourcing

After announcing its acquisition of MuJoCo and making it freely available in October 2021, the blog reported that the entire codebase had been released on GitHub. It highlighted complex mechanism modeling, readable, performant and portable code, extensibility, and detailed documentation. MuJoCo is a C library without dynamic memory allocation; the reported tests used an AMD Ryzen 9 5950X running Windows 10 and injected control noise into actuators. The near-term roadmap included batched multithreaded simulation, memory improvements for larger scenes, an incremental compiler, Unity rendering, and analytical and finite-differenced physics derivatives.

## Practical use

The release supported code review, customization, and community collaboration for robotics and physics simulation projects and helped readers assess planned performance improvements and features.

## Evidence and limitations

The blog does not provide the numerical benchmark results for the two common models, and its tests cover only the specified hardware, operating system, and testspeed setup. Python GIL limitations for batched multithreaded operations and the roadmap features remained to be addressed or implemented at the time.

[Source](https://deepmind.google/blog/open-sourcing-mujoco)
