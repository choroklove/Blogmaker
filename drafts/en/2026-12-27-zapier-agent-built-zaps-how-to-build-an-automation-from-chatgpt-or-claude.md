---
title: 'Zapier Agent-Built Zaps: How to Build an Automation From ChatGPT or Claude,
  Step by Step'
description: Describe a repeat job in ChatGPT or Claude and let Zapier run it after
  you close the chat. Includes setup steps, a copyable brief, test cases, and the
  trial and pricing dates to know.
labels:
- Zapier
- Automation
- ChatGPT
- Claude
topic: Zapier agent-built Zaps
language: en
created: '2026-12-27'
model: claude-opus-5-6
status: draft
source: google-trends
sources:
- https://zapier.com/blog/agent-built-zaps/
- https://adaptd.ai/updates/zapier-agent-built-zaps-beta/
- https://octacer.com/guides/zapier-agent-built-zaps-chatgpt-claude-build-and-test
images:
- url: https://images.unsplash.com/photo-1677506048148-0c914dd8197b
  page: https://unsplash.com/photos/a-white-board-with-sticky-notes-attached-to-it-JXyY3jRV9oI
  author: Paymo
  source: Unsplash
---

Asking an AI assistant to do the same job every Monday gets old. You have to be there, and you have to ask. Zapier now lets an assistant such as ChatGPT or Claude build the automation for you, then hands it to Zapier to run after you close the chat. The public beta opened on December 1 for free and paid accounts, and the free trial of Pro features is advertised through December 31. Here's how to build your first one, test it, and avoid a surprise on the bill.

![A whiteboard with sticky notes arranged in columns](https://images.unsplash.com/photo-1677506048148-0c914dd8197b?w=1200&q=80&auto=format&fit=crop)
*Photo by [Paymo](https://unsplash.com/@paymo?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## What an agent-built Zap is

A Zap is an automation: when one thing happens, do another. Until now you built one in Zapier's editor. With agent-built Zaps, you describe the job in your AI assistant, which writes the automation and deploys it to Zapier. Zapier then handles the app connections, the trigger, retries and the run history.

The practical difference is who stays awake. The assistant does the thinking once, at build time. After that, the Zap runs on a trigger, a schedule or a webhook, and AI is only involved in steps where you want judgment, such as sorting a message.

Zapier names Claude, ChatGPT and Cursor as supported tools, along with others that work with MCP, a standard way to connect assistants to outside services. Your existing Zaps keep running as they are.

## Dates and costs to know first (as of writing, check for updates)

| Item | What's been announced |
|---|---|
| Who can use it | All free and paid Zapier accounts, in beta |
| Free accounts | A Pro trial through December 31, 2026 |
| Assistant actions through Zapier MCP | Free until January 5, 2027, then one task per call |
| Enterprise accounts | An admin has to opt in, according to one guide |

That same guide says the trial lasts up to 30 days, and that a Zap with more than one action or a premium app turns off when a Free account's trial ends. If you're on the Free plan, build something small and check Zapier's pricing page before you depend on it.

## Set up your first Zap in six steps

1. **Pick one boring job.** It should have a clear start, a clear result and no hard decisions.
2. **Connect Zapier to your assistant.** Start at zapier.com/mcp and add it as a connector or a custom MCP server. You sign in to apps through Zapier, so never paste passwords or keys into the chat.
3. **Limit access.** Turn on only the apps and actions the job needs. If it only reads a spreadsheet, don't allow it to write to one.
4. **Describe the job.** Use the template below.
5. **Review it in Zapier.** Open the Zap and check the trigger, each action, and what data moves between them.
6. **Turn it on and watch.** Check the run history after the first few runs.

### A brief you can copy

```
Build a Zap for this job. Show me the plan before you deploy it.

Trigger: [what starts it, or which day and time]
Data to use: [app, sheet or folder, and the exact fields]
Steps: [what should happen, in order]
If information is missing: [skip it and tell me, don't guess]
Ask for my approval before: [sending, deleting, paying, posting]
Send me: [where the result or error message should go]
Use AI only for: [the one step that needs judgment, or "nothing"]
```

The missing-information line matters more than it looks. Without it, you find out what the automation does with a blank field when a customer does.

## Four starter ideas

**Weekly lead list**

```
Every Monday at 8 a.m., add new leads from the past 7 days in my CRM
to the "Leads" Google Sheet. Skip any email address already in the sheet.
```

**Finished-task updates**

```
When a task in my "Website" project is marked complete, post the task
name and owner in our Slack channel. Don't include comments.
```

**Support sorting**

```
When a support ticket arrives, label it Billing, Bug or Question.
If you're not sure, label it Needs review. Never reply to the customer.
```

**Friday numbers**

```
Every Friday at 3 p.m., pull this week's deals by stage, write a
three-sentence summary, and send it to me only.
```

Notice that none of these emails a customer. Save that for after you trust the thing.

## Test it before you trust it

Run through these cases with made-up records:

- **The normal case.** Does every step do what you expected?
- **A missing field.** Does it stop and tell you?
- **A duplicate.** Does the same person get added twice?
- **Something that should be ignored.** Is it?
- **The approval step.** Does everything after it really wait?

Then keep a loose eye on it for two weeks. Zapier says it can repair broken Zaps by itself and asks before high-risk or low-confidence fixes. You can also choose to review fixes first, which is the better setting while you're learning. Version history lets you see what changed.

## When a Zap is the wrong tool

| Your job | Better fit |
|---|---|
| Same steps every time, on a schedule or trigger | A Zap |
| A one-off question or draft | Just ask your assistant |
| Open-ended research that changes each week | An assistant's own scheduled task |
| Payments, legal notices, hiring decisions | A person, with automation only for reminders |

Zapier's own study of 2,944 workflows found that waking an AI model on a schedule to look for work cost about 2.1 times as much as running the job as a Zap. That's a vendor's figure, so treat it as a hint and compare your own usage.

## Keep your data under control

- Use a work account that your company has approved, and ask IT before connecting company apps.
- Send only the fields a step needs. A notification rarely needs a phone number.
- Zapier has one place to revoke access for all connected AI agents. Find it before you need it.
- Put one person's name on every Zap, so somebody notices when it fails.

## Frequently asked questions

**Do I need to know how to code?**
No. The assistant writes the code. You do need to read the steps and check that they match what you asked for.

**Does the Zap keep running if I cancel my AI subscription?**
Zapier runs the Zap, not your chat. You'd still want another way to edit it, and any AI steps inside the Zap have their own settings, so check those first.

**Will this replace the Zaps I already have?**
No. Zapier says existing Zaps continue unchanged and nobody is forced to migrate.

**How many tasks will it use?**
It depends on how often it runs and how many actions it takes. Look at the run history after a week and multiply.

## The bottom line

Pick the dullest job on your weekly list, fill in the brief, and build that one Zap. If it runs cleanly for two weeks, build the next. The goal isn't a clever automation. It's one less thing to remember on Monday.

*Last updated: December 27, 2026. This is a beta, and trial dates, limits and prices may change. Check Zapier's site before relying on them.*
