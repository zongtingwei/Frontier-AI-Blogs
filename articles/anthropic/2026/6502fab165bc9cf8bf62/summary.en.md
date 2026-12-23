---
article_id: 6502fab165bc9cf8bf62
source_content_hash: 8878e4dd34962241aa301f1cd6398f8deebb3ddf3cc02ada091dd29e95dfef1a
source_summary_hash: 35b86a64cc0740fdd44d1e3c7a8e9be84ab709ec51088c28a9959e250f2bb60e
generated_at: '2026-12-23T01:40:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It helped us develop a code package, hundreds of thousands of lines
  of C++ and Python
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:50+00:00'
  input_hash: e128a8b407c7c741f6e2c30c71f0b4c3c63873bd54da6b03625829819cebf7a2
---

# Will Claude discover dark matter? No, but it can help (a lot)

UC Berkeley particle physics professor Ben Safdi describes how his team used Claude Code to build the open-source simulation package axionMultiPhysics (~130k lines of C++ plus 37k lines of Python) on top of MFEM, replacing commercial software COMSOL, to optimize the shape and layout of axion dark matter detectors. After multi-round adversarial reviews, benchmarking, and deliberately planted bugs (Claude caught 71 of 72), the optimized detector design costs roughly half of the mainstream design in the literature (~$100 million), with a magnet reduced from 16 tesla to a 6-tesla scheme. Claude also helped prove a duality showing toroid and core magnet detector layouts have equal sensitivity at the same stored magnetic energy; the half-meter-tall CAL-Pathfinder detector is under construction in Berkeley with first run planned for early 2027, and Claude helped compute bucking coil positions and flag an overlooked issue where sharp edges of the SQUID housing affect the magnetic field. The author also documents Claude silently adding unspecified assumptions (steel support structures, 12-meter ceiling height, minimum clearances) without notice, which took a week to correct.

## Practical use

Offers a concrete workflow for research teams using AI to write physics simulation code: rewrite solvers from physics on top of open-source libraries, validate against published results, deploy locked tests as anti-cheating mechanisms, and run adversarial review agents specifically hunting undeclared assumptions. The code is on GitHub for reuse by researchers designing similar detectors or circuit simulations, and the cost figures (AI token costs vs. ~100k CPU hours) and a three-person team completing work that previously required multi-year teams help assess AI-assisted research ROI.

## Evidence and limitations

The halved cost, sensor performance, and 2027 run date are author-reported or planned; the CAL experiment is not yet funded and no axions have been detected, and the code—though benchmark-validated—may still contain undiscovered errors. The author notes Claude alone produced completely wrong results on a LIGO data search, requiring a human graduate student three months to reproduce and verify, and both astronomical and laboratory detection remain exploratory research, not conclusions about the nature of dark matter.

[Source](https://www.anthropic.com/research/will-claude-discover-dark-matter)
