---
title: 'Google Workspace Studio: How to Automate Email and Still Approve Every Send'
description: Google Workspace Studio can now pause a flow until you approve a step. Learn who can use it, how to build an email reply flow, which steps need approval, and how to test it safely.
labels:
- Google Workspace
- Automation
- Gmail
- Gemini
topic: Google Workspace Studio
language: en
created: '2026-12-28'
model: claude-opus-5-6
status: draft
source: google-trends
sources:
- https://workspaceupdates.googleblog.com/2026/12/more-control-over-workspace-studio-flows-with-per-step-approvals-custom-Gmail-label-triggers-and-webhook-headers.html
- https://www.techrepublic.com/article/news-google-workspace-studio-per-step-approvals/
- https://support.google.com/workspace-studio/answer/17516423?hl=en
- https://support.google.com/workspace-studio/answer/16447954?hl=en
- https://support.google.com/workspace-studio/answer/16782648?hl=en
- https://support.google.com/workspace-studio/answer/16765942?hl=en
images:
- url: https://images.unsplash.com/photo-1702047149248-a6049168d2a8
  page: https://unsplash.com/photos/a-group-of-people-sitting-around-a-table-with-laptops-E3LsanLgkLM
  author: Creatopy
  source: Unsplash
---

The scariest part of automating email is the moment it sends something you never saw. Google has added a fix to Workspace Studio, its no-code automation tool: you can now make a flow stop at a specific step and wait for your approval. The option arrived on December 14, along with a way to start flows from your own Gmail labels. Here's how to put both to work in a reply flow you can build this week.

![Coworkers with laptops around a table in a modern meeting room](https://images.unsplash.com/photo-1702047149248-a6049168d2a8?w=1200&q=80&auto=format&fit=crop)
*Photo by [Creatopy](https://unsplash.com/@creatopy?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## What Workspace Studio does

Workspace Studio connects Gmail, Drive, Sheets, Docs and Chat so routine work can run on its own. Each automation is called a flow, and every flow has the same three parts:

- **A starter**, which decides when it runs. For example, when an email arrives or every weekday at 9 a.m.
- **Steps**, which do the work in order. For example, ask Gemini for a draft, then send a reply.
- **Variables**, which pass results along. For example, dropping the email body into your Gemini prompt.

## Can you use it?

| Account | What you need |
|---|---|
| Work | Business Starter, Standard or Plus, or Enterprise Standard or Plus |
| School | An eligible Education edition or add-on; under-18s can't use AI steps |
| Personal | Access to Google Workspace Experiments |

On work and school accounts, an admin has to enable both Gemini and Studio. You build flows in a desktop browser, but an active flow keeps running whatever device you're on. (Details as of writing; check for updates.)

## Build a reply flow with an approval step

This flow drafts an answer to incoming questions, then waits for you before sending.

1. In Gmail, create a label called `Questions` and a filter that applies it to the right messages, such as anything sent to your help address.
2. Go to studio.workspace.google.com and click **New flow**.
3. Choose the starter **When I get an email** and pick your `Questions` label.
4. Click **Choose a step**, add the Gemini step, and paste in the prompt below. Insert the email body as a variable.
5. Add the Gmail step that sends a reply, and use Gemini's output as the message.
6. In that step's settings, turn on **My approval required**. It's off by default.
7. Name the flow with the pencil icon, then click **Test run** and **Start**.
8. When the result looks right, click **Turn on**.

One catch: the flow starts when a Gmail filter labels a *new* message. Labeling an old email by hand won't trigger it.

### The prompt for step 4

```
Draft a reply to the email below.
- Open by confirming the question in one sentence.
- Never invent prices, dates, policies or promises that aren't in the email.
- If something needs checking, write "I'll confirm this and get back to you."
- Keep it under 100 words, friendly and plain.
- Return only the reply text, with no subject line or notes.

Email: [insert the email body variable]
```

## Where approvals show up

When a flow reaches a protected step, it pauses and asks. You can answer in two places:

- **Google Chat:** a direct message named after the flow. Use the green action button to approve, or **Reject** to decline.
- **The Approvals page in Studio:** handle requests one at a time or in bulk. Bulk actions can't be undone.

If you reject a step, it's skipped. Requests can expire, so don't let them pile up over a long break.

Two details matter here. First, the pause covers only the step you picked. If an earlier step sends data somewhere else, it still runs, so protect that one too. Second, Gmail's reply step always asks for approval when someone outside your organization is involved, whatever your setting.

## Which steps deserve an approval

| Step | Require approval? | Why |
|---|---|---|
| Reply to a customer | Yes | You can't take it back |
| Refunds or account changes | Yes | A wrong promise costs money |
| Edit a shared document | Yes | Others rely on it |
| Send yourself a Chat alert | No | Only you see it |
| Log a row in your own Sheet | No | Easy to correct later |

A simple rule: if a mistake would reach another person, approve it first. If only you would notice, let it run.

## Test it without embarrassing yourself

A test run performs real actions, including real emails. Work through these in order:

1. Make a copy of the flow that only handles mail between your own accounts or an internal test inbox.
2. Send three fake questions: an easy one, one about pricing, and one that's vague.
3. Leave one request unapproved and confirm that nothing goes out.
4. Approve another and confirm that exactly one reply arrives.
5. Read the pricing answer closely. If Gemini made up a number, tighten the prompt.

Know the limits as well. Google allows 25 flows per account, including ones that are turned off, plus a daily cap on total runs. And before you connect an inbox that receives contracts, health details or payment information, check your company's AI policy.

## Three more flows worth building

- **Invoice log:** when an email with the `Invoices` label arrives, extract the vendor, amount and due date into a private Sheet. No approval needed.
- **Monday brief:** every Monday morning, summarize unread mail from your manager and send it to you in Chat.
- **Meeting follow-up:** draft a recap for attendees, with approval on before it goes to the group.

## FAQ

**Do I need to know how to code?**
No. You pick starters and steps from menus, and you can also describe what you want and let Gemini draft the flow.

**I can't find Workspace Studio. Why?**
Check your plan, then ask your admin whether Gemini and Studio are enabled. Personal accounts need Workspace Experiments. Smart features in your Gmail settings should also be on.

**If a teammate copies my flow, who approves?**
The person whose account runs it. Your teammate gets the requests for their copy.

**Doesn't approving everything defeat the purpose?**
You still skip the writing. After a few weeks of clean drafts, remove approval from the low-risk steps.

## The bottom line

Start with one type of question you answer every week, keep approval on, and note each edit you make before sending. Feed those edits back into the prompt and you'll soon be approving more drafts than you rewrite.

*Current as of December 28, 2026. Plans, menus and limits may change.*
