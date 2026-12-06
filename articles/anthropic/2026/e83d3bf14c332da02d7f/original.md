# Call Claude from Apple's Foundation Models framework

Source: https://claude.com/changelog/claude-in-apple-foundation-models

You can now call Claude from Apple's Foundation Models framework through the same `LanguageModelSession` API you use for Apple's on-device model.

A new Swift package adds Claude as a server-side `LanguageModel`, so an app can keep quick, local tasks on the device and hand off when a request needs multi-step reasoning, code generation, web search, or code execution.

The package is in beta and works on iOS 27, iPadOS 27, macOS 27, visionOS 27, and watchOS 27.
