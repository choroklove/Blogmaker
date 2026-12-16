---
title: "Notion AI Credits and the New AI Command Center: A Practical Guide for Teams"
description: "Notion now meters AI with Standard and Select credits, and its new AI Command Center lets admins set limits by member, group, and agent. Here's how credits work, how to stretch them, and a setup checklist."
labels: [Notion, AI agents, team productivity, AI costs]
topic: Notion AI Command Center
language: en
created: '2026-12-17'
model: claude-opus-5-5
status: draft
source: google-trends
sources:
  - https://www.notion.com/blog/notion-ai-more-for-less
  - https://www.digitaltoday.co.kr/en/view/139938/notion-launches-command-center-to-manage-enterprise-ai-usage-and-costs
  - https://www.datanet.co.kr/news/articleView.html?idxno=301335
images:
  - url: https://images.unsplash.com/photo-1551288049-bebda4e38f71
    page: https://unsplash.com/photos/graphs-of-performance-analytics-on-a-laptop-screen-JKUTrJ4vK00
    author: Luke Chesser
    source: Unsplash
  - url: https://images.unsplash.com/photo-1753955900090-d252808f350d
    page: https://unsplash.com/photos/bills-and-calculator-sit-on-a-desk-hBhouoXClKw
    author: Giorgio Tomassetti
    source: Unsplash
---

AI agents are great right up until someone asks, "Why did we run out of credits on the 12th?" Notion is tackling that question head-on. This week it launched the AI Command Center, an admin space for seeing and controlling how a workspace uses AI. It builds on the credit system Notion introduced this fall, where Business and Enterprise seats get monthly AI credits split into two pools. If your team uses Notion AI or Custom Agents, here's how the credits work, what the new controls do, and a simple setup that keeps everyone productive without surprise overages.

![Graphs of performance analytics on a laptop screen](https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=1200&q=80&auto=format&fit=crop)
*Photo by [Luke Chesser](https://unsplash.com/@lukechesser?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## How Notion AI credits work

In an October 19 blog post, Notion co-founder Akshay Kothari laid out the credit system. Each Business and Enterprise seat includes two monthly allowances:

| Credit pool | Monthly allowance per seat | Used when |
|---|---|---|
| Standard credits | 1,500 | Notion picks the model for you (the "Auto" router) |
| Select credits | 500 | You pick a specific model, or run Custom Agents |

Notion keeps the pools separate because tasks use credits at very different rates. A handful of heavy agent runs could otherwise drain a shared pool and leave everyone else stuck. Notion says the vast majority of users are unlikely to run out of their monthly credits. The system went live for new customers in October, and existing customers moved over on November 2.

A few more details worth knowing:

- **Custom Agents use Select credits.** Your own Custom Agents draw from your Select pool. Team Custom Agents do too, unless an admin funds them with workspace credits.
- **Admins can buy extra credits** for the workspace and decide where they go, such as shared agents or high-cost models.
- **Notion didn't publish per-task credit rates.** Consumption depends on how complex the task is and which model runs it.

(As of writing; check Notion's pricing and help pages for current allowances.)

## What the new AI Command Center adds

According to Digital Today and Datanet, which reported the launch on December 16, the AI Command Center is an admin-only space on Business and Enterprise plans. It lets workspace owners:

- **Set a default credit policy** for the workspace, then adjust limits for specific members, groups, or agents
- **Route extra-credit requests** to a designated approval group that can see current usage and remaining balance before approving
- **Choose which AI features and models** the organization allows, and who can build Custom Agents
- **See usage by member, group, agent, and agent owner**, and check the credit balance to plan purchases
- **Export data** through an admin API or CSV for budget reviews and internal reporting

There are limits in this first release. It manages **one workspace at a time**, with no cross-workspace reporting or organization-wide policies yet. Notion says it's working on finer control over what agents can access and do, plus activity logs for investigating unexpected behavior.

## How to make credits go further

![Bills and a calculator on a desk](https://images.unsplash.com/photo-1753955900090-d252808f350d?w=1200&q=80&auto=format&fit=crop)
*Photo by [Giorgio Tomassetti](https://unsplash.com/@gtomassetti?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

The biggest lever is simple: **let Auto choose the model**. Notion says its Auto router delivers results similar to top models at about 90% lower average cost, which it describes as making credits go about 10 times further. Auto sends simple requests to fast, efficient models and saves the heavy models for hard, multi-step work.

Practical habits that follow from that:

1. **Default to Auto for everyday work.** Summaries, rewrites, and quick questions rarely need a hand-picked model.
2. **Save Select credits for jobs that need them.** Pick a specific model only when you've seen Auto fall short on that kind of task.
3. **Batch related questions.** One well-structured request uses fewer runs than five fragmented ones.
4. **Review agent schedules.** An agent that runs every hour when daily would do burns credits quietly.
5. **Write tighter agent instructions.** Clear scope ("only look at the Sales database, only this week") keeps agents from doing unnecessary work.

Notion also reports that Custom Agent runs cost about 30% less in its testing after it rebuilt its agent infrastructure, and that agents can now run tasks for more than 24 hours. Longer runs are powerful, but they're exactly why limits matter.

## A setup checklist for admins

If you own a Business or Enterprise workspace, here's a sensible first pass with the AI Command Center:

| Step | What to do | Why |
|---|---|---|
| 1. Look before you limit | Review a few weeks of usage by member and agent | You'll see who actually needs more credits |
| 2. Set a default policy | Start everyone on the included allowance | Keeps costs predictable |
| 3. Raise limits for heavy teams only | Adjust per group, not workspace-wide | Avoids paying for unused headroom |
| 4. Name an approval group | Two or three people who can approve extra credits quickly | Prevents blocked work without opening the floodgates |
| 5. Decide who builds agents | Limit Custom Agent creation to trained owners at first | Fewer forgotten, runaway agents |
| 6. Pick allowed models | Approve the models your data policies allow | Keeps sensitive work on approved providers |
| 7. Schedule a monthly review | Export the CSV and check top agents and owners | Catches waste early |

## Tips for individual team members

Even without admin access, you can avoid being the person who runs out mid-month:

- **Check your own usage.** Notion says members can see their included credit usage and what each of their agents spends.
- **Pause agents you don't use.** An old experiment can keep running on a schedule.
- **Ask for more credits with a reason.** If your workspace uses an approval group, a short note ("weekly report agent for the sales team, saves about 3 hours") gets a faster yes.
- **Keep sensitive data in mind.** Agents can connect to many tools, so follow your company's rules on what they can read.

## Frequently asked questions

**Which plans include the AI Command Center?**
Business and Enterprise plans, for workspace owners, according to Digital Today and Datanet.

**How many AI credits do I get each month?**
Notion's October announcement lists 1,500 Standard and 500 Select credits per Business or Enterprise seat per month. Check Notion's pricing page for other plans and any updates.

**Do Custom Agents use my personal credits?**
Your own Custom Agents use your Select credits. Team Custom Agents also use Select credits by default unless an admin funds them with workspace credits.

**Can I manage several workspaces from one place?**
Not yet. The first release manages one workspace at a time.

**What happens when I run out?**
Admins can buy additional credits for the workspace, and with the AI Command Center, requests for more can go to an approval group.

## The bottom line

The AI Command Center turns AI spending from a mystery into something a team can plan. Start by looking at real usage, keep everyday work on Auto, give heavy users more room through group limits rather than workspace-wide increases, and review agents monthly. Your team keeps the productivity gains, and nobody gets an unpleasant surprise on the 12th.

*Last updated: December 17, 2026. Plans, allowances, and features change often, so check Notion's help center for the latest details.*
