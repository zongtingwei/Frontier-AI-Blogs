# Trace API requests and agent sessions with OpenTelemetry

Source: https://claude.com/changelog/opentelemetry-export-beta

You can now follow Messages API requests and Claude Managed Agents sessions in your own observability platform, next to the rest of your systems. OpenTelemetry export is in beta and sends traces to any platform that accepts OTLP.

Spans come from two places. The Claude SDK emits them in Python, TypeScript, C#, Go, Java, PHP, and Ruby. For spans from the API itself, add an [OpenTelemetry destination](https://platform.claude.com/settings/telemetry-destinations) in the Claude Console.
