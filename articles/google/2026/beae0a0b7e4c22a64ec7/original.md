# Easily customize and extend Google Workspace with Gemini in Apps Script

Source: https://workspaceupdates.googleblog.com/2026/11/customize-and-extend-workspace-with-apps-script.html

[Google Apps Script](https://script.google.com) is a powerful way to customize, connect and automate in Workspace, built right into Google Sheets, Docs, Slides, and Forms under **Extensions > Apps Script**. Now, with the Gemini side panel in Apps Script generally available, anyone across your organization can easily create, customize, and troubleshoot scripts using plain language with no coding experience required.

Instead of starting from a blank code editor, non-technical employees across any role, as well as experienced developers, can simply describe a repetitive task and let Gemini write the code. Whether you want to automatically create Calendar events from urgent Gmail messages, pull and clean real-time data into your models, or turn Sheets tables into formatted Docs reports, Gemini helps turn everyday ideas into working automations in minutes. Empowering more people to build doesn’t mean giving up oversight: scripts run natively in Workspace with a user’s existing permissions and standard OAuth consent, while IT admins retain full visibility and control in the Admin console.

Following our [public beta](https://developers.google.com/apps-script/guides/gemini) earlier this year, Gemini guides anyone from idea to working automation:

- **Go from plain language to a working script:** Describe what you want to build in your own words. Gemini understands the files across your open Apps Script project, and you can create custom automations from scratch or keep chatting to add capabilities like automatic time-based triggers.
- **Review code changes block by block:** Step through multi-block code suggestions directly in the editor and click **Accept** or **Reject** on individual blocks or click the global **Accept All** / **Reject All** suggestions before saving.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg62igLuzXKoib-jup7FuFTFCVj_MuqObbFgetBflT7rkPOmT3sJoffEVPiqwdCuyeisV8A1O8I7xdP9Fy5zBhwtiuUrdOHZJtpsy8_LKS_1T2aL3pc7w9OJUGUBGcXnABBzNT0PxXp9M0wi96lioljWA5zik-3MZIIHNKUGBS_Zikx831laUgZkQIFSZA/s1600/create%20custom%20function%20with%20Gemini%20in%20apps%20script.gif)

*Describe an automation or custom function in plain language or select a starter prompt, then review Gemini’s proposed script block by block directly in the editor.*

- **Debug runtime errors in one click:** If something doesn’t work as expected, click **Fix errors** directly inside the IDE Execution Log. Gemini diagnoses what went wrong, explains the issue in plain language, and suggests a ready-to-apply update.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh3YM9Cud6Ma6B1ifiR-g9Z7XTHc4OFXWI1t0MGr-0_aFnGoZSmdcD0qcm3UAeCkQROyEb8B1i22U1SzuXpC18RZLJKCHiaQNjxyfdryMqJrOlknfrrcZaX0AX9Ahlb0SU2izetUh29GqwNfy2WONyrnwhan_qSLYOT5z_ac0tRaMzxqAD7h5ESJSoOMtc/s1600/fix%20errors%20with%20Gemini%20in%20apps%20script.gif)

**Click* ***Fix errors*** *in the Execution log to have Gemini explain what went wrong in plain language and insert a proposed fix.**

#### Getting started

- **Admins:** Gemini in the Apps Script IDE respects your existing Apps Script service settings (Apps > Google Workspace > Drive and Docs > Google Apps Script) and Workspace generative AI access controls in the Admin console. Admins can manage access by organizational unit or group, govern data access through [OAuth app access controls](https://support.google.com/a/answer/7281227) and [external URL allowlists](https://support.google.com/a?p=url_allowlist), and monitor script activity in [Drive](https://support.google.com/a/answer/4579696) and [OAuth audit logs](https://support.google.com/a/answer/6124308). Visit the [Help Center](https://support.google.com/a) to learn more about managing Apps Script for your organization.
- **End users:** Open [script.google.com](https://script.google.com), [script.new](https://script.new), or click **Extensions > Apps Script** inside Google Sheets/Docs/Slides. The Gemini side panel opens automatically on new scripts, or can be opened anytime by clicking the **Ask Gemini** spark icon in the top right corner of the editor. Visit the Apps Script Developer Documentation to [learn more](https://developers.google.com/apps-script).

#### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): **Rapid Release and Scheduled Release domains:** Gradual rollout (up to 15 days for feature visibility) started 12th November 2026

#### Availability

- **Business:** Business Standard and Plus
- **Enterprise:** Enterprise Standard and Plus
- **Other Add-ons:** AI Expanded Access
- **Education Add-ons:** Google AI Pro for Education
- **Consumer:** Google AI Pro and Ultra

#### Resources

- Admin Help Center: [Gemini in Workspace Help Center](https://knowledge.workspace.google.com/admin/generative-ai/workspace-with-gemini/google-workspace-with-gemini)
- Apps Script [Developer Documentation](https://developers.google.com/apps-script/overview)
- Gemini in Apps Script: [Developer Documentation](https://developers.google.com/apps-script/guides/gemini)
