---
title: 'ChatGPT Dots Now Have Their Own Email Address: How to Set It Up and Use It
  Safely at Work'
description: OpenAI gave ChatGPT dots their own @dotmail.com address. Here's who can
  use it, how to set it up, what to forward, how replies and auto-review work, and
  the privacy rules to set first.
labels:
- ChatGPT
- AI agents
- email productivity
- workplace AI
topic: ChatGPT dots email address
language: en
created: '2026-12-17'
model: claude-opus-5-5
status: emailed
source: google-trends
sources:
- https://www.macrumors.com/2026/12/08/chatgpt-dots-email-addresses/
- https://datanorth.ai/news/chatgpt-dots-own-email-address
images:
- url: https://images.unsplash.com/photo-1683117927786-f146451082fb
  page: https://unsplash.com/photos/a-blue-button-with-a-white-envelope-on-it-HyyHIYz_l0A
  author: Mariia Berezovsky
  source: Unsplash
- url: https://images.unsplash.com/photo-1760349748488-bd2a7ef25ea0
  page: https://unsplash.com/photos/hands-typing-on-a-smartphone-with-a-message-on-screen-SrgMu4Fvk7E
  author: Chidera Faustina Okeke
  source: Unsplash
uploaded_at: '2026-12-17T05:03:04+00:00'
---

Most of us already live in our inboxes, so it makes sense that AI agents are moving in too. On December 8, OpenAI started giving ChatGPT dots, its always-on agents, their own email addresses. Instead of copying a thread into a chat window, you can forward it to your dot, CC it on a conversation, or email it a task. That's genuinely handy, but it also means an AI can now reply to people on your behalf. Here's how the feature works, who can use it today, and the guardrails worth setting before you start forwarding client emails.

![A blue button with a white envelope icon](https://images.unsplash.com/photo-1683117927786-f146451082fb?w=1200&q=80&auto=format&fit=crop)
*Photo by [Mariia Berezovsky](https://unsplash.com/@mariiaberezovsky?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## What dots are, and what changed

Dots are agents inside ChatGPT that can work on tasks proactively using their own cloud computer. MacRumors describes them as OpenAI's answer to Meta's Muse. Until now, you talked to a dot inside ChatGPT. With this update, each dot can have an address ending in **@dotmail.com**, so you can:

- Email it a task directly
- Forward a message or a whole thread to it
- Add it to an email conversation as a recipient

One detail stands out: according to both MacRumors and DataNorth's summary of OpenAI's help article, you **don't need to connect Gmail or Outlook** to ChatGPT for this to work. The dot has its own mailbox.

## Who can use it right now

| Plan | Status (as of writing) |
|---|---|
| ChatGPT Pro | Rolling out since December 8, 2026 |
| ChatGPT Business | Rolling out since December 8, 2026 |
| ChatGPT Enterprise | Admin preview, off by default |
| ChatGPT Plus | "Coming soon," no date given |

DataNorth also notes that dot email isn't supported for team dots, archived dots, or dots that run only on your own computer. Availability changes quickly, so check your own account. (As of writing; check the latest information.)

## How to set up your dot's email address

According to DataNorth's walkthrough of OpenAI's help article:

1. Open your dot's profile on the ChatGPT website or desktop app.
2. Go to **Customize**.
3. Under **Contact info**, click **Set up** next to Email. You can also just ask the dot to set up an address.
4. Choose a handle. Personal and Business handles can be up to 30 characters using lowercase letters, numbers, hyphens, and periods.

Two things to know before you pick a name:

- **Each dot gets one address, and you can't change it later.** Pick something professional if you'll CC it on work threads.
- **Enterprise users** get an address based on their work email rather than a custom handle.

If you send from your own company domain, DataNorth flags a quiet failure mode: if your domain's SPF and DMARC records are misconfigured, email to the dot is rejected **without a bounce message**, so the task silently never happens. If your dot seems to ignore you, ask IT to check those records.

## How to give it work by email

Email the dot from the address tied to your ChatGPT account, and put your instruction **above** the forwarded text. A few patterns that work well:

**Compare a quote and an invoice**

```
Which charges on this invoice weren't in the quote we agreed on?
List each one with the amount and the line it appears on.
Don't reply to anyone else on the thread.
```

**Flag contract changes**

```
Compare the attached contract with the version from last month.
List every change in a table: clause, old wording, new wording, and why it might matter.
```

**Find a meeting time**

```
Look at the availability everyone shared in this thread and suggest
three 30-minute slots next week. Reply only to me with the options.
```

**Turn receipts into an expense report**

```
I'm forwarding this week's receipts. Build an expense report table with
date, vendor, category, and amount, and total it at the bottom.
```

The invoice question is OpenAI's own example as cited by DataNorth; contract changes, meeting times, and receipts are the examples MacRumors reports OpenAI giving.

## How replies work, and why you should test privately first

![Hands typing on a smartphone with a message on screen](https://images.unsplash.com/photo-1760349748488-bd2a7ef25ea0?w=1200&q=80&auto=format&fit=crop)
*Photo by [Chidera Faustina Okeke](https://unsplash.com/@thefourthwxll?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

This is the part to read carefully. According to DataNorth's summary:

- **Only you can instruct the dot.** It ignores email from anyone else and doesn't take orders from people who are copied.
- **But its replies go to everyone in To and Cc**, including people outside your company.
- Before sending, an **auto-review** check looks at the content and whether the recipients match the people you included. If both pass, the dot sends **without asking you**. The help article doesn't say whether auto-review can be turned off.
- A dot **can't start a brand-new email** to someone else from its address, even if you ask.
- Every email it sends includes a line saying it comes from an AI assistant in ChatGPT, and you can't edit that line. In the EU, it always stays on.

The safest way to learn how your dot writes is to **forward threads to the dot alone** and tell it not to send anything. Once you've seen a few replies and you're comfortable with the tone and accuracy, you can start CCing it on live threads.

## Privacy rules to set before you start

DataNorth's advice is practical, and it maps well to most teams:

| Rule | Why it matters |
|---|---|
| Decide which documents staff may forward | Forwarded threads can contain other people's personal data |
| Keep personal data and draft contracts out until the setup is checked | The dot may remember details depending on your memory settings |
| Send client threads to the dot alone at first | Replies go to everyone on To and Cc |
| Enterprise admins: decide before the preview ends | OpenAI plans to turn dot email on by default for eligible workspaces unless an admin turns it off |

On data use, DataNorth reports that OpenAI treats dot email like a ChatGPT conversation. OpenAI doesn't train on Business or Enterprise workspace content by default, and personal accounts in the EEA and UK are excluded from training. Asking the dot to delete a single email removes that email, but not information it has already shared in a chat. The help article doesn't say where the mailbox is stored or how long emails are kept, so treat anything you forward as something that may stick around. (As of writing; check the latest information.)

## Frequently asked questions

**Do I need to connect my Gmail or Outlook account?**
No. The dot has its own @dotmail.com mailbox, so you can forward messages to it without connecting your inbox.

**Can I use it on ChatGPT Plus?**
Not yet, as of writing. OpenAI lists Plus support as "coming soon" without a date.

**Can other people email my dot and give it tasks?**
No. According to OpenAI's help article as summarized by DataNorth, the dot ignores email from anyone except you, and recipients have to reply to you.

**Can I change my dot's email address later?**
No. Each dot gets one address and it can't be changed, so choose the handle carefully.

**Will people know the reply came from an AI?**
Yes. Every email the dot sends includes a line saying it comes from an AI assistant in ChatGPT, and that line can't be edited.

## The bottom line

Dot email is one of the most practical agent features so far, because it meets you where work already happens. The best way to start is low-risk: forward invoices, receipts, and scheduling threads to the dot alone, review what it produces, and only then let it reply on real conversations. Set your team's forwarding rules first, and you'll get the time savings without the awkward "who sent this?" moments.

*Last updated: December 17, 2026. Features, plans, and availability change often, so check OpenAI's help center for the latest details.*
