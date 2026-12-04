# Sign a member out of Claude by API

Source: https://claude.com/changelog/sign-out-everywhere

You can now sign a member of your Claude Enterprise organization out of Claude with one Admin API call.

If a laptop goes missing or an account looks wrong, `POST /v1/organizations/users/{user_id}/sign_out` ends their sign-in sessions and trusted devices on every browser and device, along with their OAuth tokens for your organization.

The member stays in the organization and can sign in again right away. The call doesn't end API keys, cloud sessions already running, or scheduled routines, so check those separately. The endpoint is in beta and needs the `admin-user-sign-out-2026-10-08` header.
