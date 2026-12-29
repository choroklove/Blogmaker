---
title: 'Claude Sheets: How to Make a Spreadsheet by Describing It, With 3 Prompts'
description: Claude Sheets is rolling out on every plan, including Free. Learn how
  to build a budget, tracker or quote comparison, export it to Excel, and what to
  check before you share.
labels:
- Claude
- Spreadsheets
- How To
- AI Productivity
topic: Claude Sheets
language: en
created: '2026-12-30'
model: claude-opus-5-6
status: draft
source: google-trends
sources:
- https://support.claude.com/en/articles/18324300-get-started-with-claude-sheets
- https://claude.com/changelog/claude-sheets-is-generally-available
- https://dev.to/worktoolkitlab/claude-sheets-is-now-on-every-plan-claude-sheets-vs-claude-for-excel-52nf
images:
- url: https://images.unsplash.com/photo-1784334312040-5b3d4cf78b88
  page: https://unsplash.com/photos/hand-operating-laptop-displaying-data-spreadsheet-on-a-desk-qLf_ML_Rfq8
  author: Gorilla ROI Data Connector
  source: Unsplash
---

You need a budget, a project tracker or a quote comparison, and you're staring at an empty grid. Claude Sheets is built for that moment. You describe the spreadsheet, and Claude builds one with tabs, formulas and drop-downs that you can keep editing. It left beta on December 17 and is now rolling out on every plan, including Free. Here's how to make your first sheet, with prompts you can copy.

![Hand using a laptop that shows a data spreadsheet on a desk](https://images.unsplash.com/photo-1784334312040-5b3d4cf78b88?w=1200&q=80&auto=format&fit=crop)
*Photo by [Gorilla ROI Data Connector](https://unsplash.com/@gorillaroi?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## What Claude Sheets does, and what it doesn't

This is a real spreadsheet that lives inside Claude, not a table drawn in a chat reply. You can click into cells, change numbers and come back to it later.

| | Details |
|---|---|
| Plans | All plans, including Free (gradual rollout) |
| Where it works | Web, desktop, iPhone and Android apps |
| Import | Excel, CSV, Google Sheets, or paste |
| Export | .xlsx or CSV |
| Size limit | Up to 1 million filled cells |
| Not supported | Macros, VBA, Power Query, DAX, print layout, PDF export |

Using Claude at work? Team plans have it on by default. Most Enterprise organizations get it switched on January 6, 2027, unless an owner has already chosen a setting. (Current at the time of writing. Check Anthropic's help page for changes.)

## How to make your first sheet

1. Start a chat and ask for a sheet. Or open the **Artifacts** tab, click **New** and choose the **Sheets** tile.
2. Describe the purpose, the tabs, the columns and the rules in one message.
3. Type in two or three rows of numbers and check that the totals are right.
4. Fix things by asking Claude or by editing the cells yourself.
5. Download it as .xlsx if it needs to live in Excel.

If you don't see the Sheets tile, the rollout may not have reached your account yet.

## Three prompts to copy

**Monthly budget**

```
Make a 2027 budget as a sheet.
- Tabs: Transactions, Monthly Summary
- Transactions columns: date, type (income/expense), category, note, amount
- Category drop-down: housing, groceries, transport, insurance, subscriptions, fun, other
- Monthly Summary: income, expenses and what's left for each month, all as formulas
- Add 3 sample rows and label them as samples
```

**Project tracker**

```
Make a project tracker as a sheet.
- Columns: task, owner, start date, due date, status (not started/in progress/done), notes
- Turn a row red if it's past due and not done
- Show a count for each status at the top, using formulas
- Use A, B and C as placeholder owners
```

**Quote comparison**

```
Make a sheet that compares quotes from 3 vendors.
- Input cells: item, quantity, unit price per vendor, shipping, tax rate
- Formula cells: subtotal, tax and total for each vendor
- Highlight the lowest total
- Give input cells and formula cells different background colors
```

That last line is worth adding to every prompt. When inputs and formulas look different, you're far less likely to type over a calculation by accident.

## Fixing a spreadsheet you already have

Import the file, then ask before you let Claude change anything:

- "Explain what each tab does in one sentence."
- "Find cells with formula errors and tell me the cause. Don't fix them yet."
- "Add a new tab with totals by category. Leave the original tabs alone."

You can also type `=` in a cell and describe the calculation in plain English, and Claude will write the formula. If the workbook depends on macros, keep it in Excel. They won't run here.

## Newer features worth trying

The December release added a few things beyond basic tables:

- **Connected sheets** fill a tab with data from an app you've linked and refresh it with one click.
- **Dynamic sheets** let you test scenarios with sliders. Try "What happens if rent goes up 5%?"
- **Walkthroughs** give you a guided tour of a large sheet, which helps when you inherit someone else's file.
- **Pivot tables and filter views** cover the everyday analysis most people need.

## Claude Sheets, Excel or Google Sheets?

| Situation | Best starting point |
|---|---|
| You don't know how to structure it | Claude Sheets |
| The file uses macros or Power Query | Excel |
| A team already edits it every day | Whatever the team uses now |
| It's a final version for a client or boss | Export, review, then send from Excel |

You don't have to pick one forever. Building the skeleton in Claude and moving the finished file to your usual tool works well.

## Check these before you share

- **Test the math.** Recalculate one or two totals by hand. If money is involved, click into the formulas too.
- **Watch connected data.** Anyone who can open the sheet can see the data it loaded, even if they can't access the original source.
- **Leave out private details.** Use placeholder names while you're building, and check your company's rules before adding customer or salary data.
- **Know what a link does.** "Anyone with the link" is view-only, and people have to be signed in to Claude.

## FAQ

**Is Claude Sheets really free?**
It's included in the Free plan as the rollout continues. Work Claude does in a sheet counts toward your plan's usage limits, so do simple jobs like sorting yourself.

**Is it the same as Claude for Excel?**
No. Claude for Excel is an add-in that works inside your Excel workbook, and it's for paid plans. Claude Sheets is a separate spreadsheet inside Claude.

**Can I send a sheet to Google Sheets?**
Yes. Use **Send to** and pick Google Sheets. You may need to connect your account first.

**Can I save it as a PDF?**
Not yet. Export to Excel and make the PDF there.

## The bottom line

Start with the budget prompt. Add three rows, check the totals, then change one rule and see how the sheet updates. Ten minutes of that will teach you how to describe the spreadsheet you actually need.

*Current as of December 30, 2026.*
