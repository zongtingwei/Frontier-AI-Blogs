# Gemini in Google Sheets helps you create dynamic and easily referenced tables

Source: https://workspaceupdates.googleblog.com/2025/08/gemini-in-google-sheets-helps-you.html

### What’s changing

Building on the [introduction of intelligent suggestions for table conversion](http://workspaceupdates.googleblog.com/2024/08/google-sheets-suggestions-table-conversion.html), we’re now using Gemini to make tables in Sheets even more useful. Now, when you accept a “Convert to table” suggestion, Gemini will automatically format your data as a table and create a meaningful table name (e.g., Project\_Status).

Tables help organize your data, simplifying common tasks like sorting and filtering. They also enable the use of [table references](https://support.google.com/docs/answer/15637642), which use the table's meaningful name in place of cell coordinates. For example, a formula like =SUM(E2:E15) becomes the more descriptive =SUM(Office\_Expenses\[Amount\]). These names are not only easier to read and understand, but they are also easier to write, appearing in [formula autocomplete suggestions](http://workspaceupdates.googleblog.com/2024/11/table-reference-improvements-in-google-sheets.html) as you type.

Crucially, table references are dynamic. The formula's range automatically expands and contracts as you add or remove rows from your table, ensuring your calculations are always up to date and accurate, without you ever needing to manually edit cell ranges again.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiVuSDBJeNog7_7kW3xLtQmBLoGAX4JjLD3rDQH_A7U2ZQjPh7VUvHqypVTlXOirMWIQd_hkcDzhpjO3ruU_yw8wg5CdvIFLooJS7fA-vknJgMjgg6ePxmZjLU46_Ycyizgw-1z8dXPbkfGqsmgYBkb5IqL95Jg2ka51EBjhzpJbGIoaRjvWboKkWHDh1M/s16000/GeminiTableName.gif)

### Getting started

- Admins: To access Gemini in Workspace apps, users need to have smart features and personalization turned on. Admins can [turn on the personalization setting for their users in the Admin console](https://support.google.com/a/answer/10095404).
- End users:
- This feature will be on by default and can be disabled by going to *Tools > Suggestion controls > (deselect) Enable table suggestions.*
- Visit the Help Center to learn more about [using tables in Google Sheets](https://support.google.com/docs/answer/14239833).

### Rollout pace

- Rapid Release domains: Gradual rollout (up to 15 days for feature visibility) currently underway
- Scheduled Release domains: Gradual rollout (up to 15 days for feature visibility) starting on September 12, 2025

### Availability

Available for Google Workspace:

- Business Standard and Plus
- Enterprise Standard and Plus
- Customers with the Gemini Education or Gemini Education Premium add-on
- Google AI Pro and Ultra

Anyone who previously purchased these add-ons will also receive this feature:

- Gemini Business\*
- Gemini Enterprise\*

*\*As of January 15, 2025, we’re no longer offering the Gemini Business and Gemini Enterprise add-ons for sale. Please refer to[this announcement for more details](https://workspaceupdates.googleblog.com/2025/01/expanding-google-ai-to-more-of-google-workspace.html).* 

### Resources

- [Google Help: Collaborate with Gemini in Google Sheets](https://support.google.com/docs/answer/14218565?hl=en&sjid=18317434446311439557-NA)
- [Google Help: Use tables in Google Sheets](https://support.google.com/docs/answer/14239833) 
- [Google Help: Use table references in Google Sheets](https://support.google.com/docs/answer/15637642)
- [Google Workspace Updates Blog: New ways to quickly format and organize data with Tables in Google Sheets](https://workspaceupdates.googleblog.com/2024/05/tables-in-google-sheets.html)
