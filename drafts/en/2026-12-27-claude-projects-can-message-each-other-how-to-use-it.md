---
title: 'Claude Projects Can Now Message Each Other: How to Use It, With 5 Messages
  to Copy'
description: A new beta lets one Claude project update, ask or assign work to another.
  See who can use it, five messages to copy, which permission to choose, and how to
  keep private projects separate.
labels:
- Claude
- AI Productivity
- Workflow
- Prompts
topic: Claude projects messaging
language: en
created: '2026-12-27'
model: claude-opus-5-6
status: draft
source: google-trends
sources:
- https://code.claude.com/docs/en/claude-projects
- https://claude.com/changelog/projects-can-message-each-other
- https://www.datastudios.org/post/claude-projects-message-each-other-beta-pro-max-ultra
images:
- url: https://images.unsplash.com/photo-1611224885990-ab7363d1f2a9
  page: https://unsplash.com/photos/sticky-notes-for-project-management-OXmym9cuaEY
  author: Eden Constantino
  source: Unsplash
---

If you keep separate Claude projects for separate jobs, you've probably been the messenger between them. A date changes in one, and you copy the news into two others. On December 22, Anthropic added a beta feature that lets your projects message each other. You tell Claude what to pass on and which project should get it. Here's how it works, what to type, and which permission button to press.

![Three paper notes labeled To Do, Doing and Done, held in one hand](https://images.unsplash.com/photo-1611224885990-ab7363d1f2a9?w=1200&q=80&auto=format&fit=crop)
*Photo by [Eden Constantino](https://unsplash.com/@edenconstantin0?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## What project messaging does

Claude in one project can now contact Claude in another project you own. It can share a decision, ask a question or hand over a piece of work. The other project answers using its own instructions and memory, and the reply shows up in the conversation you sent the message from.

That second part is the useful bit. Your newsletter project already knows your tone, your schedule and past issues. Rather than explaining all that somewhere else, you can ask it.

### Which "projects" these are

Claude has two kinds. Classic projects group chats and reference files. The newer kind has one main conversation where you hand over tasks, and Claude runs them as separate threads and reports back. Messaging belongs to the newer kind.

## Who can use it (as of writing, check for updates)

| Question | Answer |
|---|---|
| Plans | Pro, Max and Ultra |
| Where | claude.ai/code, the Code tab in the desktop app, and the iOS and Android apps |
| Not available in | The terminal version of Claude Code, the VS Code extension and the JetBrains plugin |
| Whose projects | Only your own. Projects can't be shared with other people |
| Status | Beta, so details may change |

The newer projects are themselves rolling out gradually on individual plans. If you don't see **Projects** in the sidebar or under **More**, Anthropic's documentation links to a waitlist.

## Send your first message

1. Open the project the message should come from.
2. Say what to send, and name the project it should go to.
3. The first time you message a project, Claude shows you the text and asks permission. Read it.
4. Choose a button, then wait for the reply in the same conversation.

Clear names help. "Website launch" and "Customer newsletter" are easier to tell apart than "Work" and "Work 2," so rename vague projects before you start.

## Five messages worth copying

**Share a decision**

```
Tell my Customer newsletter project that the launch moved to January 22.
Ask it to list any drafts that still use the old date.
```

**Ask a question**

```
Ask my Support tickets project for the three most common questions
in December. No customer names or email addresses.
```

**Hand over work**

```
Send this table format to my Monthly report project and ask it to use
the format in the January draft. Draft only. Don't send it to anyone.
```

**Check for mismatches**

```
Ask my Website launch project which product names and prices it's using.
Compare them with the ones here and show the differences in a table.
```

**Close out the day**

```
Summarize what we decided here today in five bullets and send it to my
Event planning project. Show me the summary before you send it.
```

A good message has three parts: the fact, the request, and the limit. Write it as if the reader hasn't seen your conversation. "The date changed" means nothing on the other end. "The launch moved from January 15 to January 22" does.

## Allow once, always allow, or deny?

| Button | What happens | Use it when |
|---|---|---|
| Allow once | Sends this one message | You're new to this, or the topic is sensitive |
| Always allow | Sends it, and lets the two projects message each other from then on | The two projects work together every day |
| Deny | Doesn't send it | The text or the destination is wrong |

"Always allow" covers both directions. The other project will also be able to message this one without asking. Spend a few days on "Allow once" and see what gets sent before you change it.

### Keep some projects separate

Messaging is on by default. For a project that holds contracts, HR files or client material, you may want it off:

1. At claude.ai/code or in the desktop app, open that project's settings.
2. Go to **General**.
3. Turn off **Let this project and other projects message each other**.

Turning it off also clears the "Always allow" choices for that project.

A simple rule is to connect projects that serve the same goal, and isolate any project whose contents you've promised to keep private. If you handle work for several clients, don't link their projects.

## Watch your usage

Projects use up a plan faster than a single chat, because the main conversation and each running thread all count. A message can add to that if the receiving project starts new work.

To keep it modest:

- Add "Just note this, don't start any work" when you're only sharing news.
- Send one summary at the end of the day instead of ten small updates.
- Ask for a short answer, such as "reply in three bullets."
- Check **Usage** in the project's settings to see which threads use the most.

## Do you need this, or something simpler?

| Situation | Try this |
|---|---|
| Two long-running projects affect each other | Project messaging |
| The same rule applies everywhere | Put it in each project's instructions |
| You need one fact, once | Copy and paste it |
| A coworker needs the information | Send them a message or a document |
| Everything is about one goal | Use a single project |

If two of your projects talk constantly, that may be a sign they should be one project.

## Frequently asked questions

**Can I message a coworker's project?**
No. A project belongs to one user, so messages only travel between your own.

**Does it work on Team or Enterprise plans?**
Anthropic's documentation lists Pro, Max and Ultra for messaging. It doesn't list Team or Enterprise.

**Does it cost extra?**
No separate price has been published, but the work counts toward your plan's usage limits.

**Is it only for programmers?**
No. The feature sits in the Code area, but the documentation includes examples such as a folder of contracts or a set of support tickets. You can upload documents instead of connecting code.

**What if I pick "Always allow" and change my mind?**
Turn messaging off in that project's settings. That clears the choice, and you can turn it on again afterward.

## The bottom line

Pick two projects that you already copy things between. Send one message with a fact, a request and a limit, and press "Allow once." If the reply saves you a round of copying and pasting, you've found a pair worth connecting.

*Last updated: December 27, 2026. Project messaging is in beta, so plans, menus and behavior may change. Check Anthropic's documentation for current details.*
