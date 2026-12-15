# More control over Workspace Studio flows with per-step approvals, custom Gmail label triggers, and webhook headers

Source: https://workspaceupdates.googleblog.com/2026/12/more-control-over-workspace-studio-flows-with-per-step-approvals-custom-Gmail-label-triggers-and-webhook-headers.html

We’re introducing several updates in Google Workspace Studio to give flow creators finer control over how automations are triggered, reviewed, and connected to external services:

**Per-step approval controls (“My approval required”):** You can now require your manual approval before any individual action step runs by turning on the “My approval required” toggle in that step’s configuration panel (off by default). Steps with approval enabled display an “Approval required” badge on the flow canvas, pause execution until you respond, and override auto-approve defaults. Review requests appear on the Workspace Studio Approvals page (and via Google Chat notifications, if enabled).

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEifW8iD1aHyptZLJIjai-X3HwC1gnf5tQBKHpZGWHGul5KzmBO-_CoFjnyVm7yJ_2hi-3ucgKF-syPCYxaaz3RrZbwSdhjpAhDrwUuicRWFa0FQXkZwWaLuJrXwZjHOZD30h_9rdwEovNJp0YS2cIG4zC9zxNqHJLG8fX1L_lEuHljgLbw0rHgkob9zeXc/s1600/More%20control%20over%20Workspace%20Studio%20flows%20with%20per-step%20approvals,%20custom%20Gmail%20label%20triggers,%20and%20webhook%20headers%20-%207448%20-%201.png) | 
| *Turning on “My approval required” adds an “Approval required” badge to the step and pauses execution for your review each time it runs.*   | 

**Trigger flows using custom Gmail labels:** In the “When I get an email” starter (under “Specific emails”), the Gmail label dropdown now includes your custom, user-created Gmail labels sorted alphabetically below built-in labels (such as Important, Personal, and Promotional).

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjxc3gWWoiyp4qZkBlIBm3IYjrewFW7MKNGW3JOjxACg1vXphaB_l0lv5-KQZ9DRr4KCDaNHs_6j0sLmTQsI586_I37CGyUFNZgDWA6VrC6e-5rAyNLfLy6uZLIY5MJvhfE50ATjR8wXp3m0MLLhBH9yuqIoitiLwbiyP4z-jCZmhuuGJRpYltGkXuw5i8/s1600/More%20control%20over%20Workspace%20Studio%20flows%20with%20per-step%20approvals,%20custom%20Gmail%20label%20triggers,%20and%20webhook%20headers%20-%207448%20-%202.png) | 
| *Custom Gmail labels now appear alphabetically below built-in labels in the “When I get an email” starter.* | 

**Custom HTTP headers in the “Send a webhook” step:** When configuring a “Send a webhook” step, expand “Show more” to add custom HTTP request headers as key-value pairs—for example, authentication details (such as Authorization or X-API-Key), Content-Type, or custom routing metadata. Header values are encrypted at rest and excluded from execution activity and error logs. When a webhook step requires approval, the approval card shows the URL and effective headers so you can verify exactly what will be sent before approving.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgMp-HB73U7YGV1O91UQN2u_2wI9U_AyFQ1vxn1WRcRU7_hjHZutVPUhg6dSkITIuO70r4PDKe-tozovl2Xm4qcNYpNQ06NXOwczg_s6TdzPDjdSRE51XjdLPvHjy1qsP3dFyD8RYouRlZ7NB19_kdtcBv27Ma__j3NLhXFgJJu154DOmBY1OMzfJdOZfQ/w381-h640/More%20control%20over%20Workspace%20Studio%20flows%20with%20per-step%20approvals,%20custom%20Gmail%20label%20triggers,%20and%20webhook%20headers%20-%207448%20-%203.png) | 
| *Expand “Show more” in the “Send a webhook” step to configure up to 50 static HTTP header key-value pairs.* | 

**Easier browsing on the Approvals page:** The Workspace Studio Approvals page now supports infinite scrolling so you can view all of your pending approvals without pagination limits.

As teams automate more day-to-day workflows across Workspace and third-party tools, they need both flexibility and confidence that critical actions won’t run unchecked. These updates help you:

- **Add human oversight right where it matters:** Keep routine steps fully automated while pausing high-stakes actions—like sending external emails, updating key records, or calling external endpoints—for your explicit review.
- **Build on the inbox organization you already use:** Pair Workspace Studio directly with your existing Gmail filters and custom label taxonomies instead of recreating filtering logic in every flow.
- **Connect securely to more external APIs:** Integrate with internal endpoints and third-party services that require authentication headers or custom metadata while keeping sensitive header values encrypted at rest and out of activity logs.

**Additional details**

- **Gmail custom label timing:** Because custom labels are part of the “When I get an email” starter, flows only trigger when a Gmail filter applies a label automatically as a new email arrives. Manually adding a label to an existing email later will not trigger the flow.
- **Webhook header limits & behavior:** You can add up to 50 static plaintext header rows per “Send a webhook” step. Dynamic variable chips are not supported in header fields in this release. Completely blank rows are removed automatically on save, and if duplicate header keys are entered, the last row’s value is sent.

### Getting started

- **Admins:**
- Per-step approvals (“My approval required”), custom Gmail label triggers, and infinite scrolling on the Approvals page have no new admin controls and inherit your existing Workspace Studio domain and organizational unit policies.
- Custom headers in the “Send a webhook” step follow your existing webhook Admin console settings and URL allowlists, which remain OFF by default unless enabled under *Apps > Google Workspace > Workspace Studio*. Visit the Help Center to [learn more about managing access to steps and starters in Workspace Studio](https://knowledge.workspace.google.com/admin/studio/manage-access-to-steps-and-starters-in-workspace-studio#service).
- **End users:**
- These updates will be available directly in [Google Workspace Studio](https://studio.workspace.google.com/) once rolled out. The “My approval required” toggle is OFF by default for each step and can be enabled individually in the flow builder.
- Visit the Help Center to [learn more about supported starters and steps in Workspace Studio](https://support.google.com/workspace-studio/table/17176961) and [sending webhooks](https://support.google.com/workspace-studio/answer/16521900).

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Available now

### Availability

- **Business:** Business Starter, Standard, and Plus
- **Enterprise:** Enterprise Standard and Plus
- **Education:** Education Fundamentals, Standard, and Plus
- **Education Add-ons:** Google AI Pro for Education; Teaching and Learning
- **Other Add-ons:** Google AI Ultra for Business; AI Expanded Access

### Resources

- Google Workspace Admin Help: [Workspace Studio](https://support.google.com/a/topic/16443963)
- Google Workspace Admin Help: [Manage access to steps and starters in Workspace Studio](https://knowledge.workspace.google.com/admin/studio/manage-access-to-steps-and-starters-in-workspace-studio#service)
- Workspace Studio Help: [Get Started with Workspace Studio](https://support.google.com/workspace-studio#topic=16433255)
- Workspace Studio Help: [Supported starters and steps in Workspace Studio](https://support.google.com/workspace-studio/table/17176961)
- Workspace Studio Help: [Send a webhook in Workspace Studio](https://support.google.com/workspace-studio/answer/16521900)
- YouTube: [Workspace Studio Playlist](https://www.youtube.com/playlist?list=PLDdffPXqmxKNtTUF7H3mab3HEnXzxRi8V)
- Discord: [Workspace Studio Channel](https://discord.com/channels/1439825892833755370/1442898214184292402)
