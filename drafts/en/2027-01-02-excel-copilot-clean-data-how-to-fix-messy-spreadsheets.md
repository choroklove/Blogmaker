---
title: 'Excel Copilot clean-data: How to Fix Messy Spreadsheets and Check the Results'
description: Use the @clean-data skill in Excel Copilot to fix spaces, dates and duplicates. Includes three prompts, a five-minute check and free options without Copilot.
labels:
- Excel
- Microsoft Copilot
- AI Productivity
- How To
topic: Excel Copilot clean-data
language: en
created: '2027-01-02'
model: claude-opus-5-6
status: draft
source: google-trends
sources:
- https://support.microsoft.com/en-us/excel/copilot/copilot-in-excel-microsoft-skills
- https://www.geeky-gadgets.com/microsoft-excel-copilot-clean-data/
- https://kinetics.co.nz/copilot-excel-skills-clean-data/
- https://finance.biggo.com/news/544f2c45-3bfd-4428-81ca-ef0295eff6e2
images:
- url: https://images.unsplash.com/photo-1762558978967-709b17a00415
  page: https://unsplash.com/photos/woman-working-on-a-laptop-with-spreadsheet-data-hpbduAj7wew
  author: Rodrigo Rodrigues | WOLF Λ R T
  source: Unsplash
---

You build a pivot table and "Chicago" shows up three times: once normally, once with a trailing space and once as "Chicago, IL". Messy data is one of the biggest time sinks in Excel. Copilot now has a built-in skill called **clean-data** that looks for these problems, explains them and suggests fixes you can accept or reject. Here's how to use it, how to check its work and what to do if you don't have Copilot.

![A person working on a laptop with spreadsheet data](https://images.unsplash.com/photo-1762558978967-709b17a00415?w=1200&q=80&auto=format&fit=crop)
*Photo by [Rodrigo Rodrigues | WOLF Λ R T](https://unsplash.com/@wolfart32?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## What clean-data looks for

Microsoft says the skill finds issues that can break formulas, lookups and PivotTables.

| Problem | Example | What it breaks |
|---|---|---|
| Extra spaces | `"Chicago "` and `"Chicago"` | Lookups and groups |
| Inconsistent text | `ACME`, `Acme` | Reports that look sloppy |
| Inconsistent dates | `3/4/26`, `April 3, 2026` | Sorting and monthly totals |
| Duplicate values | The same invoice twice | Totals and counts |
| Wrong data type | The number 250 stored as text | SUM and averages |

It doesn't change everything silently. Copilot tells you what it found and proposes corrections, and you choose which ones to apply.

## What you need

- Excel for Windows, Mac or the web
- A plan that includes editing with Copilot. Reported options are a commercial Microsoft 365 Copilot license, Microsoft 365 Premium, or Personal or Family with AI credits.
- On Family and Premium, only the subscription owner gets the AI features.

Microsoft began the wide rollout in October 2026, and its support page still says the skill may not be available to everyone. Plans and features change, so check your own account before you pay for anything.

## How to run it, step by step

1. **Make a copy of your file.** Name it something like `sales-cleaned.xlsx` and leave the original alone.
2. **Turn your data into a table.** Click inside it and press Ctrl+T. This makes it easier to tell Copilot what to work on.
3. **Open Copilot** in Excel.
4. **Type `@clean-data`**, or choose the skill from the Skills menu.
5. **Say exactly what to check,** using one of the prompts below.
6. **Answer its questions.** It may ask which date format you want, for example.
7. **Review each suggestion** and apply only the ones you agree with.

If you don't like the result, press Ctrl+Z. For files in OneDrive or SharePoint, you can also go back with Version History.

## Three prompts to copy

**Look before you touch anything**

```
@clean-data Check the table on Sheet1, but don't change anything yet.
List each problem you find, the column, how many rows it affects
and two example cells. Put the riskiest problems first.
```

**Get ready for a pivot table**

```
@clean-data Prepare the Sales table for a pivot table by region
and month. Fix extra spaces and inconsistent capitalization in Region.
Convert dates to YYYY-MM-DD. If a date could be read two ways,
don't change it. List it for me instead.
```

**Handle duplicates carefully**

```
@clean-data Find possible duplicates in the Invoices table.
Treat rows as duplicates only if invoice number, customer and
amount all match. Don't delete anything. Show me the row numbers.
```

These prompts all set limits. "Clean this up" leaves Copilot to guess. "Fix spaces in column B and list unclear dates" doesn't.

## Check the fixes in five minutes

AI can misread a spreadsheet, so don't approve everything at once. Before and after the cleanup, write down these numbers:

- [ ] **Row count.** Did any rows disappear?
- [ ] **Total of your main number column.** If it changed, find out why. A higher total may just mean text was turned into numbers.
- [ ] **Number of unique names** in columns like Region or Customer. It should go down, not up.
- [ ] **Earliest and latest dates.** Nothing should land in the wrong year.
- [ ] **Ten random rows** compared with the original file.

You can get most of these with simple formulas:

```
=ROWS(Sales)
=SUM(Sales[Amount])
=COUNTA(UNIQUE(Sales[Region]))
=MIN(Sales[Date])
=MAX(Sales[Date])
```

### Be extra careful with dates

`3/4/26` is March 4 in the US and April 3 in much of the world. Copilot can't know which one the sender meant. If your data comes from several countries, ask where each file came from before you convert anything.

### Keep the zeros

ZIP codes, product codes and employee IDs can start with a zero. If they're turned into numbers, `02134` becomes `2134`. Tell Copilot to leave those columns as text.

## No Copilot? Use these built-in tools

You can fix most of the same problems for free with regular Excel.

| Problem | What to use |
|---|---|
| Extra spaces | `=TRIM(A2)` |
| Mixed capitalization | `=PROPER(A2)` or `=UPPER(A2)` |
| Numbers stored as text | `=VALUE(A2)` |
| Duplicates | Data tab, then **Remove Duplicates** |
| Dates stored as text | Data tab, then **Text to Columns** |
| Different spellings | Find and Replace (Ctrl+H) |

If you clean the same kind of file every week, try **Power Query** from the Data tab. It remembers your steps, so next week you only have to refresh.

## FAQ

**Will it change my file without asking?**
The skill is designed to propose fixes and let you choose. Work on a copy anyway.

**Is this the same as the Clean Data button?**
No. Excel added a Clean Data feature on the Data tab in 2025 that suggests fixes for text, number formats and spaces. The newer skill works through chat, so you can add instructions and ask why it flagged something.

**Can I use it with customer data?**
Follow your company's rules. Use your work account, not a personal one, and remove columns you don't need, such as phone numbers or birth dates.

**I don't see the skill. What now?**
Update Excel and confirm that your plan includes Copilot. Your organization may have turned skills off, or the rollout may not have reached you.

## The bottom line

Pick one messy file, make a copy and start with the "don't change anything yet" prompt. The list of problems alone can save you an hour. Then fix one type of issue at a time, and check your totals before you share the results.

*Current as of January 2, 2027.*
