---
title: "Gemini Helium Explained: What Google's New Fast Model Changes in the Gemini App, Search, and Workspace"
description: "Google's Gemini Helium replaces the month-old Hydrogen model in the Gemini app, AI Mode, and Workspace. What changes for everyday users, who gets it, prompts to try in Docs, Sheets, and Slides, and developer pricing."
labels: [Gemini, Google Workspace, AI Models, Productivity]
topic: Gemini Helium
language: en
created: '2026-12-20'
model: claude-opus-5-5
status: draft
source: google-trends
sources:
  - https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/
  - https://9to5google.com/2026/12/18/gemini-helium/
  - https://workspaceupdates.googleblog.com/2026/12/introducing-gemini-helium-in-google-workspace.html
  - https://aiweekly.co/ai-news-today
images:
  - url: https://images.unsplash.com/photo-1504868584819-f8e8b4b6d7e3
    page: https://unsplash.com/photos/turned-on-black-and-grey-laptop-computer-mcSDtbWXUZU
    author: Lukas Blazek
    source: Unsplash
  - url: https://images.unsplash.com/photo-1548092372-0d1bd40894a3
    page: https://unsplash.com/photos/closeup-photo-of-turned-on-blue-and-white-laptop-computer-iIJrUoeRoCQ
    author: Philipp Katzenberger
    source: Unsplash
---

Google is moving fast with its model names. Just over a month after launching Gemini 4 Hydrogen, the company introduced Gemini Helium on December 18 as its replacement for speed-focused, high-volume work. If you use the Gemini app, AI Mode in Search, or Gemini inside Docs, Sheets, and Slides, Helium is the model that will increasingly answer you, often without you choosing it. This guide explains what Helium is in plain terms, who gets it and where, what you will actually notice, a set of prompts worth trying at work, and the key numbers for developers.

![A laptop screen showing data charts](https://images.unsplash.com/photo-1504868584819-f8e8b4b6d7e3?w=1200&q=80&auto=format&fit=crop)
*Photo by [Lukas Blazek](https://unsplash.com/@goumbik?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## What Gemini Helium is

Helium is Google's new model built for speed and efficiency. Google describes it as designed for high-volume workloads, parallel subagents, and everyday multi-step tasks. Think of it as the "quick but capable" option in the Gemini lineup, in the same role that earlier Flash models played.

Google also simplified its naming: unlike Hydrogen, Helium drops the "4" generation number. The headline claims from Google's announcement:

- **Same top score, fewer words.** At its default thinking setting, Helium matches Hydrogen's top intelligence score while using more than 40% fewer output tokens. Fewer tokens generally means faster answers.
- **Faster coding turns.** Up to 2x faster per coding turn at its highest thinking level.
- **Higher benchmark scores.** On the Artificial Analysis Intelligence Index, Helium scores 55 at its top setting versus 50 for Hydrogen.
- **Fewer made-up claims.** In Google's internal coding tests, fabricated claims were nearly halved and unrequested actions were cut by more than half.
- **Harder to trick.** Prompt injection success dropped to 1.3% from 3.7% on Google's benchmark.

These numbers come from Google itself, so independent testing may tell a more nuanced story. Still, the direction is clear: faster, cheaper, and a bit more reliable than the model it replaces.

## Who gets Helium, and where

| Where | Who | Notes |
|---|---|---|
| Gemini app | All users | Free users get it through auto model selection when it fits the prompt; it is also the default model for the Gemini agent |
| AI Mode in Search | Google AI Pro and Ultra subscribers | Rolling out |
| Workspace features (Docs, Sheets, Slides, Apps Script) | Eligible Workspace editions and Google AI Pro and Ultra subscribers | Extended rollout from December 18, may take more than 15 days |
| Gemini API, AI Studio, Antigravity | Developers | Free and paid tiers |

According to the Workspace Updates blog, the Gemini app is available now for business, enterprise, education, frontline, nonprofit, and personal accounts, while the in-app features in Docs, Sheets, Slides, and Apps Script are on a slower rollout. There is no opt-in switch for end users; Helium arrives automatically. Admins keep control through the existing Gemini settings in the Admin console. (As of this writing; check for the latest details.)

## What you will notice day to day

For most people, Helium won't announce itself with a new button. The changes show up in how Gemini behaves:

- **Quicker replies.** Google says Helium responds faster with "fresher, better-grounded responses."
- **Smoother multi-step tasks.** Requests that chain several steps, such as "find the numbers, put them in a table, then draft an email," should finish more reliably.
- **Better long-document work.** Google highlights long-document analysis and legal or due-diligence style review among Helium's strengths.
- **A stronger Gemini agent.** Helium is now the default model behind the Gemini agent, the feature that carries out tasks on your behalf.

If you are on the free plan, you may get Helium on some prompts and another model on others, because the app picks automatically.

![A laptop screen turned on at a desk](https://images.unsplash.com/photo-1548092372-0d1bd40894a3?w=1200&q=80&auto=format&fit=crop)
*Photo by [Philipp Katzenberger](https://unsplash.com/@fantasyflip?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## Prompts to try at work

Google's Workspace announcement includes example tasks that show where Helium is meant to shine. Here are ready-to-copy versions you can adapt.

**1. Summarize a deck (Gemini in Slides or the Gemini app)**
> "Summarize this quarterly review deck in five bullet points, then list every open action item in a table with columns for task, owner, and due date."

**2. Compare two proposals (Gemini in Docs)**
> "Compare these two vendor proposals. Make a table showing differences in scope, timeline, price, and compliance requirements, and flag anything that is missing from either one."

**3. Make sense of customer feedback (Gemini in Sheets)**
> "Group the feedback in column C into five recurring themes. For each theme, give a one-line summary, the number of comments, and two representative quotes."

**4. Turn messy notes into an email (Gemini in Docs)**
> "Turn these rough meeting notes into a follow-up email for the team. Start with the decisions, then the next steps with owners, and keep it under 150 words."

**5. Automate a small chore (Apps Script)**
> "Write an Apps Script that emails me every Monday at 9 a.m. with a list of rows in this sheet where the status column says 'Overdue'."

As always, double-check facts and figures before sharing anything Gemini produces, and don't paste confidential information into tools your organization hasn't approved.

## For developers: pricing and settings

| Item | Gemini Helium |
|---|---|
| Input price | $1.50 per million tokens |
| Output price | $7.50 per million tokens |
| Context window | 1 million tokens |
| Thinking levels | minimal (returning), low, medium, high (default), xhigh |
| Available in | Gemini API, Google AI Studio, Google Antigravity |

Pricing is the same as Hydrogen, according to 9to5Google, so the savings come from Helium using fewer tokens to reach the same result. Google estimates live coding costs drop by 20% to 30% at medium thinking. The returning "minimal" thinking level is aimed at latency-sensitive jobs such as routing and labeling. (Prices as of this writing; check Google's pricing page before you budget.)

## Frequently asked questions

**Do I need to do anything to get Helium?**
No. It rolls out automatically in the Gemini app, AI Mode for eligible subscribers, and Workspace features as they reach your account.

**Is Helium free?**
Free Gemini app users can get Helium through automatic model selection. AI Mode and Workspace features are tied to Google AI Pro, Ultra, or eligible Workspace plans.

**What happened to Gemini 4 Hydrogen?**
Helium replaces Hydrogen, which launched a little over a month earlier, for speed-focused and high-volume work.

**Why don't I see Helium in Docs or Sheets yet?**
Google says the Workspace rollout is extended and may take longer than 15 days to reach every account.

**Is it the most powerful Gemini model?**
No. Helium is positioned as the fast, efficient option. Google's larger models remain the choice for the hardest reasoning tasks.

## The bottom line

Gemini Helium is less about a flashy new feature and more about making the tools you already use feel quicker and more dependable. If Gemini is part of your daily workflow, try one of the prompts above on a real task this week and see whether multi-step requests come back faster and cleaner than before. If you build with the API, the same price with fewer tokens per answer makes Helium worth a side-by-side test.

*Last updated: December 20, 2026. Availability, rollout timing, and pricing may change, so check Google's latest announcements.*
