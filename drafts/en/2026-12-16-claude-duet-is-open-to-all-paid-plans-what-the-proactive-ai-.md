---
title: 'Claude Duet Is Open to All Paid Plans: What the Proactive AI Agent Does'
description: Anthropic took Claude Duet out of research preview on Dec 10, 2026. Here's
  what the proactive agent does, who can use it, how approvals and limits work, and
  how to set it up so it actually helps.
labels:
- Claude
- AI agents
- productivity
- Anthropic
- AI tools
topic: Claude Duet
language: en
created: '2026-12-16'
model: claude-opus-5-5
status: emailed
source: google-trends
sources:
- https://claude.com/changelog/claude-duet-out-of-research-preview
- https://www.unite.ai/anthropic-ends-claude-duet-research-preview-and-removes-waitlist/
- https://www.vktr.com/ai-platforms/claude-duet-anthropic-previews-an-ai-agent-that-messages-you-first/
images:
- url: https://images.unsplash.com/photo-1515378791036-0648a3ef77b2
  page: https://unsplash.com/photos/Hcfwew744z4
  author: Christin Hume
  source: Unsplash
- url: https://images.unsplash.com/photo-1523705480679-b5d0cc17a656
  page: https://unsplash.com/photos/date-organizer-clipboard-lUShu7PHIGA
  author: Eco Warrior Princess
  source: Unsplash
uploaded_at: '2026-12-16T00:56:18+00:00'
---

Most AI assistants wait for you to type something. Claude Duet works the other way around: it checks your email, calendar, and other connected tools on its own, flags what needs you, and gets started on the rest. On December 10, 2026, Anthropic took Duet out of research preview and dropped the waitlist. If you're on a paid Claude plan, here's what you're getting, how it handles permissions, and how to set it up so it saves time instead of adding noise.

![A person working on a laptop at a desk](https://images.unsplash.com/photo-1515378791036-0648a3ef77b2?w=1200&q=80&auto=format&fit=crop)
*Photo by [Christin Hume](https://unsplash.com/@christinhumephoto?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## What Claude Duet is

Duet is a proactive agent from Anthropic. According to the company's changelog, it checks connected tools like your email and calendar and picks up tasks without waiting to be asked. It runs on Claude Opus 5.5 by default and uses its own cloud computer and browser, so work keeps going after you close the app.

In practice, that looks like:

- **A morning brief** with your priorities, overnight updates, and meeting prep.
- **Regular check-ins** across your connected apps every few hours.
- **Deliverables** for bigger jobs, such as research briefs, financial models, or slide decks you can edit.

Unite.AI reports that Duet supports more than 15,000 connectors and plugins and uses a remote browser for sites without a connector. It also works alongside Claude projects, Claude Code sessions, and Cowork tasks, with a Tasks tab that lists active, saved, and past work.

## Who can use it, and where

| Detail | What Anthropic says |
|---|---|
| Launch out of preview | December 10, 2026 |
| Plans | Pro, Max, Ultra, and Team (Enterprise can request private-beta access) |
| Platforms | iOS, Android, Mac, and the web |
| Regions | 153 countries, based on billing country; not available in the EEA, UK, or Switzerland yet |
| Team plans | Turns on automatically December 17, 2026 unless owners turn it on sooner or keep it off |
| Extra cost | None on supported plans |

If you run a Team workspace and aren't ready for it, now is the time to check your admin settings before December 17. Unite.AI notes that organizations with certain network or device-trust controls aren't switched on automatically. (As of writing; check the latest details.)

## What changed since the preview

Duet first opened as a waitlist-only research preview on October 21, 2026, for US Pro and Max users. VKTR's coverage from that time lists a few limits: users couldn't watch Duet work or take over its browser. Anthropic's December release says Duet now finishes more of the work, interrupts you less, integrates more deeply with other Claude products, and shows more of what it's doing.

Specifically, Unite.AI reports:

- You can **watch the cloud browser**, take over for a step like signing in, and hand it back.
- It asks about **33% less often** before email, calendar, and document work.
- When it needs a decision, it gives you a **recommendation** instead of an open question.
- You can set **standing rules** for recurring permissions.

![A clipboard with a date organizer and planning notes](https://images.unsplash.com/photo-1523705480679-b5d0cc17a656?w=1200&q=80&auto=format&fit=crop)
*Photo by [Eco Warrior Princess](https://unsplash.com/@ecowarriorprincess?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## How approvals work (read this before you connect email)

A proactive agent is only useful if you trust what it does without you. Here's how Duet handles that, based on Anthropic's changelog and Unite.AI:

- **Asks before consequential actions**, like sending sensitive messages, making payments, or deleting things. It always asks before paying.
- **Doesn't ask for everything.** Small steps, like saving a draft or adding a calendar event with no guests, can happen automatically. Tasks you've scheduled may also run without a prompt.
- **Some things are off-limits even with approval:** trading securities, moving money between accounts, and accessing another person's account.
- **Two extra safety checks** run outside the main model: one tests whether important actions match what you intended, and one scans outgoing messages for sensitive information. Anthropic says these are layers, not a complete defense.
- **Credentials stay out of reach.** Passwords, app tokens, and browser cookies are designed to stay outside the model. The exception is when you take over the browser and hand it back, since Claude can then read the page.

**Practical tip:** if you take over the cloud browser to sign in, close or clear anything sensitive on the page before handing control back.

## How usage limits work

Duet doesn't have its own separate allowance. It shares your Claude and Claude Code usage limits. Per Unite.AI:

- Morning briefs and check-ins count toward your **weekly** limit, not the five-hour session limit.
- If you hit a limit, briefs and check-ins pause until the reset, unless a Team admin allows usage credits.
- Scheduled routines continue only if usage credits are enabled.

To use less, you can turn off briefs or check-ins, stop routines, or pause all proactive work.

## A simple setup that actually helps

Proactive agents can get noisy. Here's a setup that keeps Duet useful:

1. **Connect only what you need.** Start with email and calendar. Add Slack or a CRM later.
2. **Shape the morning brief.** Tell it what matters:

```
In my morning brief, only include: meetings with external people,
emails from my manager or clients that need a reply today,
and deadlines in the next 48 hours. Skip newsletters and FYI threads.
```

3. **Set one standing rule at a time.** For example:

```
You can save reply drafts and add calendar holds with no guests without asking.
Always ask before sending any email or accepting any meeting.
```

4. **Give it one recurring job.** A weekly summary of open action items across your inbox is a good first routine.
5. **Review for a week, then loosen up.** Approve or correct its suggestions. Once it's reliably right, give it more room.

## FAQ

**Does Claude Duet cost extra?**
No. Anthropic says it's included at no additional cost on supported paid plans. It does draw on your existing usage limits.

**Is it available on the free plan?**
No. It's for Pro, Max, Ultra, and Team subscribers. Enterprise customers can request private-beta access.

**Can I use it in the UK or EU?**
Not yet. Anthropic says it's working to add support for the EEA, UK, and Switzerland.

**Will it send emails without asking me?**
Anthropic says it checks with you before important actions like sending an email. Scheduled tasks may run without a prompt, so set your rules carefully.

**Does my laptop need to stay on?**
No. Duet uses its own cloud computer and browser, so it keeps working after you close the app.

## The bottom line

Claude Duet is a shift from "ask and answer" to an assistant that shows up with the day's priorities already sorted. Start small with a focused morning brief and clear rules about what it may do alone, keep an eye on your weekly usage, and give it more responsibility as it earns your trust.

*Last updated: December 16, 2026. Plans, regions, and features change often; check Anthropic's changelog for the latest.*
