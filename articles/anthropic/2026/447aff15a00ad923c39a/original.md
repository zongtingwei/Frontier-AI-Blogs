# Manage spend limits through the Claude Enterprise Admin API

Source: https://claude.com/changelog/spend-limits-api

Claude Enterprise admins can manage member spend limits and approve or deny requests for higher limits through the Admin API, so they can connect their own approval tools. These features were previously in public beta and are now generally available.

For each member, admins can read the effective limit, where that limit comes from, and spend so far this month. They can also set or clear a per-user override and approve or deny increase requests.

The API is available to Claude Enterprise organizations. The Primary Owner creates an Admin API key with the spend limits scopes.
