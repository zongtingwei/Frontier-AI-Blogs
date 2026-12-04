# Manage Claude Enterprise members with the Admin API

Source: https://claude.com/changelog/admin-api-enterprise-user-management

IT can now onboard and offboard people from its own systems with the Admin API, in beta for every Claude Enterprise organization.

- Members: list them, find one by email address, change a role, or remove someone
- Invites: send and withdraw them
- Groups: manage groups and who belongs to them
- Custom roles: read them

Requests for groups and custom roles need the `anthropic-beta: ce-user-management-2026-07-13` header. Requests for members and invites need no beta header.
