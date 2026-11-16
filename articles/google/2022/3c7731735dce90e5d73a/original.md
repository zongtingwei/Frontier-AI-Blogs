# Intelligent corrections for formulas in Google Sheets

Source: https://workspaceupdates.googleblog.com/2022/04/intelligent-corrections-for-formulas-in.html

### Quick Summary

Last year, we launched [formula suggestions](https://workspaceupdates.googleblog.com/2021/08/intelligent-formula-and-function-suggestions-in-google-sheets.html) in Sheets, which recommend formulas for specific cells based on the data you are analyzing. Now, you can write formulas faster and with higher confidence with formula corrections. These intelligent, context-aware corrections help you improve and troubleshoot many different kinds of formulas. Some examples include:

- VLOOKUP errors
- Missing cells in range input
- Locking ranges when applying formulas across cells

Whenever you insert a formula that Sheets detects may be improved, a suggestion box will appear with details on a new version that can replace the current formula, including the ability to accept or reject it.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjQF4EuUz4OsGjcQNJSE36HZ9flx0-qVo3q3DlYggLQVYHzgHrsFNkaY0m0RUm6N78CinXv1F5lBvdc4A7dMso561ODkRgNuB-xordlj5046rXQEZLpMO1sIIEF0bEp2m7LVCdQlAD4sNAaI6XwdIgyJ6VnICxbS-xx7KKzmp7FvoCZNLG1iKWK4Kf2/w640-h536/unnamed%20(2).gif>)

For example, the above correction helps users when writing VLOOKUP functions, which only return values to the right of the matched cell. The correction suggests a combination of INDEX and MATCH functions to reverse the column order in the formula.

### Getting started

- **Admins:** There is no admin control for these features.
- **End users:** This feature will be available by default and can be disabled by going to Tools > Enable formula corrections or from the three-dot menu of the suggestion dialog box. Visit the Help Center to learn more about [using formulas and functions in Google Sheets.](https://support.google.com/docs/answer/46977)

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Extended rollout (potentially longer than 15 days for feature visibility) starting on April 14

### Availability

- Available to all Google Workspace customers, as well as legacy G Suite Basic and Business customers, and users with personal Google Accounts.
