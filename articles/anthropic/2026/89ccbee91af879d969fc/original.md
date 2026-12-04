# Claude Managed Agents can now delegate to specialist agents and grade the work

Source: https://claude.com/changelog/managed-agents-multiagent-outcomes

Two ways to take on bigger jobs with Claude Managed Agents are now in public beta, under the standard `managed-agents-2026-04-01` beta header.

- **Multiagent orchestration:** a lead agent breaks the job into pieces and hands each one to a specialist with its own model, prompt, and tools. The specialists work in parallel on a shared filesystem, and you can trace which agent did what in the Claude Console.
- **Outcomes:** you write a rubric for what success looks like. A separate grader checks the output against it in its own context window, says what needs to change, and the agent takes another pass.

Webhooks are supported too, so you can define an outcome, let the agent run, and get notified when it is done.
