# Control Room

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-09

OpenAI introduces Control Room, a central system for tracking model workloads across its research infrastructure and quickly halting them when safety or security issues arise. Workloads request a job_id at startup, and inference engines verify with Control Room before each response, rejecting requests for terminated jobs; the maximum time from an intervention decision to stopping model output is 35 seconds (attributed to the authorization cache layer). The system is fail-closed: if Control Room is down or disabled, all inference requests are rejected until the service recovers.

## Practical use

Offers a reference design for centralized kill-switch mechanisms over training and evaluation inference workloads: the division of responsibilities between the workload layer and the inference layer, job_id-based authorization, the fail-closed principle, and tolerance for anomalous workload code.

## Evidence and limitations

The post describes OpenAI's internal deployment for research-side workloads at the time; the external model-serving stack, being already centralized, did not use the system. The 35-second figure is an officially reported upper bound being optimized toward zero, fail-closed coverage then applied to frontier-model research workloads with rollout to the rest ongoing within days, and descriptions of monitoring integration and a DNS incident come from OpenAI's own reporting as background links.

[Source](https://openai.com/index/control-room)
