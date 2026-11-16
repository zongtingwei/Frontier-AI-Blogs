# New ways to quickly format and organize data with tables in Google Sheets

Source: https://workspaceupdates.googleblog.com/2024/05/tables-in-google-sheets.html

This announcement was part of [Google Cloud Next ‘24](https://cloud.withgoogle.com/next). Visit the [Workspace Blog](https://workspace.google.com/blog/product-announcements/new-generative-ai-and-security-innovations) to learn more about the next wave of innovations in Workspace, including enhancements to Gemini for Google Workspace.

### What’s changing

To help solve for this, we’re excited to announce tables in Google Sheets. With tables, you can simplify and accelerate spreadsheet building by bringing format and structure to unorganized ranges. By selecting your data range and going to Format > Convert to table, Sheets now does the heavy lifting to format and organize data with a polished design including column types, filters, color coding, dropdown menus and more.

![Convert to table in Google Sheets](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEilvwg3oNeP_FvKzSDPuTFjfjTJZ57zojjB3_IOl7Ob0gbZHOuJZqaPlJObc5I2SS2dBDrISomGxJ7SC-EO875iZqUQJ1lREDZYwFCdWhYRwoJw5waJy5wFJB4TZx5qwJI_RLKDgqLwY46JN8FwlRQXX69lYHDXgh6uIXoolUE4sxEENj79FysZ241acW0/s16000/ConvertToTable.gif)

Here’s how using tables reduces the time you would usually spend manually formatting data:

- **Auto-applied formatting:** When you convert your data to a table, Sheets automatically applies formatting to polish your data so that all inputs are properly aligned, reducing the need for manual changes. You can further customize your table by changing colors, readjusting the row height, and more.
- **Column types:** For each column, you can set the appropriate column type (e.g., date, currency, dropdown), and your table will make sure all entered data has the right formatting based on the column type. Data entered that does not align with a set column type will result in a warning.
- **Unified menu**: Above the table, you will see a menu option to manage table-level settings (e.g., adjust table range) and take action (e.g., create a filter view for your table).
- **Table references:** Table references are a special way to refer to a table or parts of a table in a formula. When you convert your data to a table, Sheets provides a name for the table and each column header. When you reference table elements by name, the references update whenever you add or remove data from the table. For example: Instead of explicit cell references: =COUNTIF(B2:B10, “P0”), you can use table references: =COUNTIF(Task\_tracker\[Priority\], “P0”).

When you are using tables, you’ll also have access to our new type of view,

**group by**, where you can aggregate your data into groups based on a selected column. For instance, you can decide to group all data at the same priority level in one place, as shown below.

![Group by view in Tables in Google Sheets](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi8SHyaP6BFTZjSZ7xdEphV8L14MwpD0JDQV9YCjr5Un2LgmmSagfLs1yw7jChBc90wODjIFfYxfnxSjs38_kFg4u_JWhDMQAQcJ5H71_NdJf6SCGxI-fILh8nlZJ_Tj_6_MEfq_UWWxTb5qNSvPUHkh1GcMdOk41rqO07Rh1B5nteLjIIvUUak0zS2yb4/s16000/GroupByView.gif)

![Pre-built tables in Sheets](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjWDut0hnULO3nZxz5qNxM1tZuo5pbfFQd81DPdIKwHWvAFld6-jv9z_D2bGca6eBI0EUx-aiqSNUKGz9Su_q4Hy2HWgG16Jmel3lBF_dESuJ6K9A5sYjkiQOeVA69QjjKYDJESmfS5vsx1CbdXmEdLLwtbGnXz-hqMT6kjQMNrTbwbbjKonu-y9ZOrxq0/s16000/BrowsingTables.gif)

### Who’s impacted

End users

### Why it matters

Tables will transform the way teams organize their data, simplify data creation, and reduce the repetitive tasks needed to format, input, and update data. They also allow teams to confidently share data widely while maintaining its integrity and consistency.

Tables are well suited for tracking and organizing information such as project tracking, event planning, and inventory management.

### Getting started

- **Admins:** There is no admin control for this feature.
- **End users:** Visit the Help Center to learn more about [using tables in Google Sheets](https://support.google.com/docs/answer/14239833).

### Rollout pace

- [Rapid Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on May 8, 2024, with expected completion by June 13, 2024
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on June 13, 2024

### Availability

- Available to all Google Workspace customers, Google Workspace Individual subscribers, and users with personal Google accounts
