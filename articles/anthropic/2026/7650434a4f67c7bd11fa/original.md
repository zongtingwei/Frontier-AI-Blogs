# Manage agents as code with ant apply

Source: https://claude.com/changelog/ant-apply

Your agents can now change through the same review as your code. Version 1.30.0 of the `ant` CLI adds `ant apply`: describe agents, environments, skills, memory stores, and deployments in files in your repository, run the command, and approve the plan it prints.

Commit the `claude-lock.json` lockfile it writes so later runs, on your machine or in CI, update the same resources instead of creating new ones.
