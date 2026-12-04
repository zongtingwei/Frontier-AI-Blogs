# Admins can block specific models in Claude Code

Source: https://claude.com/changelog/claude-code-denied-models

Admins can now block specific models in Claude Code with the `deniedModels` managed setting, even when `availableModels` allows them.

If your team approves each model before it's used, set `availableModelsMatch` to `exact` and an `availableModels` entry allows only the version it names, so new releases stay blocked until you list them.
