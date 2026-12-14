---
title: 'Automating Excel Reports with AI: A Practical Guide for Office Workers (with
  Copy-and-Paste Prompts)'
description: Learn how to build formulas, PivotTables, and recurring Excel reports
  with Copilot in Excel, Gemini in Google Sheets, or ChatGPT and Claude, plus sample
  prompts you can copy and a checklist to verify results.
labels:
- Excel
- Copilot
- Google Sheets
- AI productivity
- reporting
topic: Automating Excel reports with AI
language: en
created: '2026-12-14'
model: claude-opus-5-5
status: uploaded_draft
source: topics-file
sources:
- https://justinmckelvey.com/blog/copilot-for-excel
- https://www.usecarly.com/blog/excel-ai/
- https://www.jotform.com/ai/how-to-use-gemini-in-google-sheets/
- https://workspaceupdates.googleblog.com/2026/04/build-and-edit-complex-spreadsheets-with-Gemini-in-Google-Sheets.html
post_id: '1176735093544418610'
post_url: https://dreaming-santiago.blogspot.com/
uploaded_at: '2026-12-14T10:22:44+00:00'
images:
- url: https://images.unsplash.com/photo-1759752393975-7ca7b302fcc6
  page: https://unsplash.com/photos/hands-typing-on-a-laptop-with-a-spreadsheet-on-screen-iDqNlr1Y1_w
  author: Bluestonex
  source: Unsplash
- url: https://images.unsplash.com/photo-1526628953301-3e589a6a8b74
  page: https://unsplash.com/photos/turned-on-monitoring-screen-qwtCeJ5cLYs
  author: Stephen Dawson
  source: Unsplash
updated_at: '2026-12-14T10:29:45+00:00'
---

If your week includes a recurring Excel report, you already know the routine: export the data, clean it up, rebuild the same formulas, refresh the PivotTable, and format everything before it goes out. AI can now handle a big chunk of that work, and you don't need to memorize a single function name to use it. This guide shows how to automate Excel reporting with the AI tools most office workers already have access to, along with prompts you can copy and a checklist to make sure the numbers are right.

![Hands typing on a laptop with a spreadsheet on screen](https://images.unsplash.com/photo-1759752393975-7ca7b302fcc6?w=1200&q=80&auto=format&fit=crop)
*Photo by [Bluestonex](https://unsplash.com/@bluestonex_apphaus?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## Your Three Options

There are three practical ways to bring AI into spreadsheet work. Which one fits depends on what your company pays for.

| Option | Where it works | What it does | What you need |
|---|---|---|---|
| Copilot in Excel | Side panel inside Excel | Edits the workbook directly: formulas, charts, PivotTables, formatting | A Microsoft 365 plan that includes Copilot |
| Gemini in Google Sheets | Gemini icon in the top-right of Sheets | Formulas, pivot tables, charts, and the =AI function for tagging and summarizing | Eligible paid Workspace plan or a personal Google AI plan |
| ChatGPT or Claude | Separate chat window | Writes formulas and step-by-step instructions you paste in yourself | Works on free plans |

*Availability and pricing as of December 2026. Check official pages for the latest.*

### What to Know About Each

**Copilot in Excel** can add and rename sheets, change values, generate formulas across sheets, and build charts and PivotTables linked to your data. According to a September 2026 guide that cites Microsoft's documentation, it works in three modes: Edit (changes the workbook), Plan (shows its approach first), and Chat (answers only). It works best on data in tables or table-like ranges; reports with lots of merged cells aren't supported. Saving the file to OneDrive or SharePoint is recommended.

On pricing, the Microsoft 365 Copilot Business add-on was listed at $21 per user per month, with an $18 promotional rate through December 31, 2026. Consumer Microsoft 365 Personal and Family plans include AI credits, and Microsoft 365 Premium is $19.99 per month. One limitation worth noting: Copilot only acts when you open the workbook and ask. It doesn't run on a schedule by itself.

**Gemini in Google Sheets** isn't available on free Google accounts. It can generate formulas from plain-language requests, build pivot tables and charts from a prompt, and use the =AI function to categorize or summarize text in up to 350 selected cells per prompt. Google announced in April 2026 that Gemini can build entire spreadsheets from one prompt, initially in English and in the US only.

**ChatGPT and Claude** don't touch your file directly, which some people actually prefer. You describe your columns, get a formula or instructions, and paste them in. It's free, and you stay in control of every change.

## Step 1: Clean Up Your Data First

Every AI tool works better with tidy data. Before you prompt anything:

1. Put **one header row** at the top (Date, Region, Rep, Product, Revenue).
2. **Remove merged cells** and blank rows in the middle of the data.
3. In Excel, select the data and press **Ctrl+T** to convert it to a table.
4. Make sure dates are real dates and numbers are real numbers, not text.

This five-minute step prevents most AI mistakes.

## Step 2: Generate Formulas with Plain Language

If you're using ChatGPT or Claude, always describe your **column letters and row range**. If you're using Copilot or Gemini, you can usually skip that, since they read the sheet.

**Conditional totals:**

```
In my Excel sheet, column A is Date, B is Region, C is Sales Rep,
and D is Revenue. Data runs from row 2 to row 1000.
Write a formula that sums Revenue for the "West" region in November 2026.
Explain how it works in plain English, one part at a time.
```

**Lookups from another sheet:**

```
Sheet1 has product codes in column A. A sheet called "Prices" has
product codes in column A and unit prices in column B.
Write a formula for Sheet1 column E that pulls the matching unit price.
If the code isn't found, show "Missing".
```

**Fixing a broken formula:**

```
This formula returns #N/A. Explain why and give me a corrected version:
=VLOOKUP(A2,Prices!A:B,3,FALSE)
```

**Copilot or Gemini version (shorter):**

```
Add a column that calculates profit margin for each product.
```

## Step 3: Build the PivotTable

![A data reporting dashboard on a laptop screen](https://images.unsplash.com/photo-1526628953301-3e589a6a8b74?w=1200&q=80&auto=format&fit=crop)
*Photo by [Stephen Dawson](https://unsplash.com/@dawson2406?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

For PivotTables, just say what to group by and what to total.

**In Copilot or Gemini:**

```
Create a PivotTable on a new sheet showing total revenue by month (rows)
and region (columns), with grand totals. Then add a column chart from it.
```

**In ChatGPT or Claude:**

```
I'm new to Excel. My data has Date in column A, Region in column B,
and Revenue in column C. Walk me through creating a PivotTable showing
revenue by month and region, click by click. Include how to group
dates by month.
```

## Step 4: Turn It into a Repeatable Weekly Report

The real automation happens when next week's report takes minutes instead of an hour.

1. **Keep a template workbook.** Formulas and PivotTables point to a table, so new data flows in when you paste it.
2. **Paste new data into the same table.** Tables expand automatically, so formulas and pivots pick up the new rows.
3. **Refresh the PivotTable** (Data > Refresh All).
4. **Ask AI for the summary paragraph:**

```
Here are this week's totals by region compared to last week:
[paste the small summary table]
Write a 4-sentence summary for my manager highlighting the biggest
change, any region that declined, and one question worth looking into.
Use only these numbers.
```

You can also ask ChatGPT or Claude to write a short VBA macro or Office Script that does the formatting steps you repeat every week. Always test it on a copy of the file first.

## Step 5: Verify Before You Send

AI-generated formulas are usually right, but "usually" isn't good enough for a report your boss will read. Microsoft itself advises checking Copilot's output. Use this quick checklist:

- **Spot-check totals.** Filter to a few rows and add them up manually.
- **Check ranges.** Make sure formulas cover every row of data, not a fixed range that will miss new rows.
- **Watch criteria.** Confirm the formula filters for the right region, date, or product.
- **Know how to undo.** Copilot's edits save to the file, so check that version history is on before you let it make changes.

## Keep Sensitive Data Out of Chat Tools

- Don't paste customer names, salaries, or other confidential data into a general chat assistant unless your company allows it.
- You rarely need real data to get a formula. Column names and a few made-up sample rows work just as well.
- Use your company's approved tool when one exists.

## Frequently Asked Questions

**Can I do this for free?**
Yes. Asking ChatGPT or Claude for formulas on their free plans and pasting the results into Excel costs nothing. Copilot in Excel and Gemini in Sheets require paid plans.

**Will Copilot update my report automatically every Monday?**
Not on its own. Copilot acts when you open the workbook and ask. For a scheduled process, you'd need other automation tools.

**Does this work with Google Sheets instead of Excel?**
Yes. Gemini in Sheets works similarly, and ChatGPT or Claude can write Google Sheets formulas too. Just mention that you're using Google Sheets.

**What if my data has merged cells?**
Unmerge them and convert the data into a simple table first. AI tools struggle with report-style layouts.

## The Bottom Line

You don't need to be an Excel expert to build reliable reports anymore. Clean your data into a table, describe what you want in plain language, save the workbook as a template, and verify the numbers before you send. Start with one report this week. Once it works, the next one will take a fraction of the time.

*Information current as of December 14, 2026. Features and pricing change often, so check Microsoft's and Google's official pages for the latest details.*
