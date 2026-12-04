# Let the API pick the fallback model after a refusal

Source: https://claude.com/changelog/fallbacks-default-mode

Set `fallbacks` to `"default"` and the API retries a declined request on the fallback model we recommend for its refusal category, so you don't have to choose models or write retry logic. For categories with no recommended fallback, the refusal stands.

Server-side fallback is in beta, and this mode needs the `server-side-fallback-2026-07-01` header.
