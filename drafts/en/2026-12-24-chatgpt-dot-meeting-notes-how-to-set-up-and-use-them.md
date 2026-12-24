---
title: 'ChatGPT Dot Meeting Notes: How to Set Them Up on a Mac, Ask Private Questions and Get Consent Right'
description: Your ChatGPT dot can now follow meetings on a Mac and write up notes and action items. See which plans qualify, the setup steps, consent wording, prompts and retention defaults.
labels:
- ChatGPT
- Meeting Notes
- AI Agents
- Productivity
topic: ChatGPT dot meeting notes
language: en
created: '2026-12-24'
model: claude-opus-5-6
status: draft
source: google-trends
sources:
- https://learn.chatgpt.com/docs/dots/meetings
- https://www.digitalapplied.com/blog/chatgpt-dot-meeting-notes-plans-setup-permission
- https://www.neowin.net/news/chatgpts-always-on-ai-agents-can-now-follow-your-meetings-and-act-on-them/
- https://www.beri.net/article/openai-chatgpt-dot-meetings-transcription-macos-business-enterprise-consent-reminder-user-only-transcripts-retained-indefinitely-admin-enable-january-14-billing-checklist
images:
- url: https://images.unsplash.com/photo-1681993301317-2778fd518d4f
  page: https://unsplash.com/photos/three-people-sitting-at-a-table-with-laptops-and-notebooks-Uzwig52Fpqg
  author: Derek Coleman
  source: Unsplash
- url: https://images.unsplash.com/photo-1633431302384-94c9ea026f9d
  page: https://unsplash.com/photos/a-group-of-people-sitting-around-a-table-with-a-laptop-xyRq7HTrH_4
  author: Zest Tea
  source: Unsplash
---

It's hard to listen, speak and take notes at the same time. On December 22, OpenAI gave dots, its always-on ChatGPT agents, a way to help: your dot can now follow a meeting through your Mac, answer private questions while people are talking, and leave you with notes and action items. There's an important catch, though. Nobody else on the call can see it. Here's who gets the feature, how to set it up, and how to use it without surprising your colleagues.

![Three people in a meeting with laptops and notebooks](https://images.unsplash.com/photo-1681993301317-2778fd518d4f?w=1200&q=80&auto=format&fit=crop)
*Photo by [Derek Coleman](https://unsplash.com/@derektuff?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## Who can use it (as of writing, check for updates)

| Plan | Dot meeting notes | Alternative |
|---|---|---|
| Plus | No | ChatGPT Record |
| Pro | No | Meetings plugin (beta) or Record |
| Business | Yes, reported as on by default | Meetings plugin (beta) |
| Enterprise | Yes, once an admin enables it | Ask your admin |

The rollout is gradual, so an eligible account may not show it yet. You also need:

- a personal dot in your Business or Enterprise workspace
- a Mac, since there's no Windows or phone version of dot meeting notes
- the ChatGPT macOS app, version 26.1218.0 or later

OpenAI says taking notes costs nothing extra. Enterprise customers should note that billing for dots begins January 14, 2027.

## Set it up once

1. Update the ChatGPT app on your Mac.
2. Open your dot and choose **Customize > Meetings**.
3. Grant microphone permission when asked.
4. Connect your calendar.
5. Turn on meeting reminders, so your dot prompts you before a call.

## Run your first meeting

1. **Ask everyone first.** If one person says no, don't record.
2. In your dot's chat, select the calendar icon at the top right to open **Meetings**, then choose **Take notes**.
3. Look for the timer. That's your confirmation that recording has started.
4. To ask a private question, select your dot's portrait next to the timer.
5. When you're done, select the timer and choose **Stop**.
6. Wait a few minutes, then open **Space > Meetings** to find your notes.

Two details are easy to miss. The reminder offers a **Join & take notes** button, which you should use only when everyone has already agreed. And leaving the call may not stop the recording, so always press Stop yourself.

## The consent part isn't optional

![A group of coworkers meeting around a table with a laptop](https://images.unsplash.com/photo-1633431302384-94c9ea026f9d?w=1200&q=80&auto=format&fit=crop)
*Photo by [Zest Tea](https://unsplash.com/@zesttea?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

Your dot doesn't join as a participant, doesn't appear in the attendee list and doesn't notify anyone. The consent reminder in the app is shown only to you. That means telling people is your job.

You could add this to the invitation:

```
I'd like to use ChatGPT to transcribe this meeting and draft notes.
If you'd rather I didn't, reply before the call and I'll take notes by hand.
```

Then repeat it out loud at the start:

```
Before we begin: I'm using an AI tool to transcribe and summarize this call.
Is everyone okay with that?
```

Tell late arrivals too. Some places require every participant to agree before a private conversation is recorded, and the rules vary by state and country. For calls with customers or people abroad, check with your legal or compliance team first.

## Prompts to use during and after a meeting

**Catch something you missed**

```
What did we just agree to send the client: the full deck or only the pricing page?
Include who said it and the deadline. If it wasn't settled, say so.
```

**Get a clean action list**

```
From [meeting title, date], list only the tasks people agreed to.
Columns: task, owner, due date, what was said.
Put ideas that weren't decided in a separate list.
```

**Draft the follow-up**

```
Draft a follow-up email with the decisions from this meeting.
Five sentences at most. Copy dates and amounts exactly.
Show me the draft. Don't send it.
```

Your dot may also offer help before you ask. If you promise a quote by Thursday, it can prepare a draft for you to review. Treat that as a head start and read it closely, because a transcription slip can turn into a wrong number in a document.

## Where the recording goes

Your Mac's microphone and system audio are sent to OpenAI for transcription. Reporting on OpenAI's admin guide lists these defaults:

| Record | Default |
|---|---|
| Audio | Deleted after processing |
| Transcript | Kept indefinitely |
| Finished notes | Follows your workspace's Space policy |

The second row deserves attention. Admins can shorten transcript retention, but individual members can't. Notes are private until you share them, so remove personal or confidential details before you do.

If you run the workspace, settle these questions before people start using it:

- Which meetings are off limits, such as performance reviews or negotiations?
- How long should transcripts be kept?
- Who may receive shared notes?
- Will you allow it on calls with outsiders?

## Dot, Meetings plugin or Record?

ChatGPT now has three ways to capture a conversation, and the names are confusing.

- **Dot meeting notes** suit Business and Enterprise users who want live answers and follow-up work.
- **The Meetings plugin** is a beta for Pro and Business on Mac. It stops automatically after four hours.
- **Record** is the older option, and the one available to Plus subscribers.

Each has its own settings, so an admin who turns one off hasn't turned off the others.

## Frequently asked questions

**Does it work for in-person meetings?**
Yes, according to coverage of the launch. It listens through your Mac's microphone, so place the laptop where it can hear everyone.

**Which languages does it support?**
OpenAI's guide to dot meetings doesn't list them. Test a short internal call before you rely on it.

**Can other attendees see my questions?**
No. Your chat with the dot is private.

**Why can't I find the option?**
Check that you're in your work account, using your personal dot and running the latest app. After that, ask your admin.

## The bottom line

This is a useful step up from passive transcription, mainly because you can ask "what did we decide?" while there's still time to fix a misunderstanding. Start with a low-stakes internal meeting, get clear consent, press Stop yourself, and check names and numbers before anything leaves your account.

*Last updated: December 24, 2026. The feature is still rolling out, so plans, menus and defaults may change. This article is general information, not legal advice.*
