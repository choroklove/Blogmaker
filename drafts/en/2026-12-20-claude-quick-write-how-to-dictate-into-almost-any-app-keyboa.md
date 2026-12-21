---
title: "Claude Quick Write: How to Dictate Into Almost Any App, Keyboard Shortcuts, and What Gets Stored"
description: "Anthropic's new Quick write beta lets you hold a key, speak, and have Claude type at your cursor in almost any desktop app, even on the free plan. Setup steps, shortcuts for Mac and Windows, work examples, and privacy details."
labels: [Claude, Quick Write, Dictation, Productivity Tools]
topic: Claude Quick write
language: en
created: '2026-12-20'
model: claude-opus-5-5
status: draft
source: google-trends
sources:
  - https://support.claude.com/en/articles/18981055-use-quick-write-in-claude-desktop
  - https://www.macrumors.com/2026/12/17/anthropic-claude-quick-write/
  - https://zdnet.co.kr/view/?no=20261218083402
images:
  - url: https://images.unsplash.com/photo-1515378791036-0648a3ef77b2
    page: https://unsplash.com/photos/Hcfwew744z4
    author: Christin Hume
    source: Unsplash
  - url: https://images.unsplash.com/photo-1545239351-ef35f43d514b
    page: https://unsplash.com/photos/person-using-macbook-pro-and-holding-cappuccino-ylveRpZ8L1s
    author: Sincerely Media
    source: Unsplash
---

If you spend a big part of your day typing short replies, status updates, and notes, Anthropic's latest Claude update is aimed squarely at you. On December 17, the company added a beta feature called Quick write to the Claude desktop app. Hold a key, speak, and your words appear wherever your cursor is: an email, a chat window, a document, a form. It also cleans up the way people actually talk, so "let's meet at 3, actually, make it 4" comes out as "Let's meet at 4." Here is who can use it, how to set it up, the default shortcuts, practical ways to use it at work, and exactly what Anthropic says it keeps.

![A person working on a laptop at a desk](https://images.unsplash.com/photo-1515378791036-0648a3ef77b2?w=1200&q=80&auto=format&fit=crop)
*Photo by [Christin Hume](https://unsplash.com/@christinhumephoto?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## What Quick write does

Quick write has three modes, each tied to its own key.

- **Dictate:** Hold the key and talk. Your words are typed at the cursor, either exactly as spoken or tidied up by Claude if you turn on the "Clean up dictation" option.
- **Speak a request:** Hold a different key combination and ask Claude for something, such as "Write a polite reply saying I can't make Thursday." Claude writes it and types it in.
- **Type a request:** If you are somewhere you can't talk, a third key opens a small box where you type the request instead.

If you select text first, Claude works on that selection. You can ask it to shorten a paragraph, soften the tone, or answer a question about what you highlighted. Short new text is usually typed right away; longer results appear as a preview you can accept.

## Who can use it

| Item | Details |
|---|---|
| Plans | Free, Pro, Max, and Ultra (beta). Team and Enterprise are not supported yet |
| Operating systems | macOS 14 or later, Windows, Linux with X11 (Wayland is not supported) |
| App version | Claude Desktop 19.28495.0 or later |
| Dictation languages | 60, up from 23 (non-English languages are in beta) |
| Dictation length | Stops automatically after two minutes |

Anthropic announced two related voice updates at the same time. Voice mode now supports 50 languages, and a new live translation feature in the Claude mobile apps lets two people who speak different languages talk through one phone while Claude translates each side out loud. Live translation is in beta for Pro, Max, and Ultra subscribers. (As of this writing; check for the latest details.)

## How to turn it on

1. Update the Claude desktop app.
2. Open **Settings > Desktop app** (in the older layout, **Settings > System**).
3. Under Quick write, turn on **Dictate anywhere**.
4. Read the notice about what gets sent to Anthropic, then click **Got it**.
5. On a Mac, allow **Accessibility** and **Microphone** access when prompted.

## Keyboard shortcuts

| Action | Mac | Windows and Linux |
|---|---|---|
| Dictate | Hold Right Command | Hold Right Ctrl |
| Speak a request | Hold Right Command + Right Option | Hold Right Ctrl + Right Shift |
| Type a request | Hold Right Option | Hold Right Alt |
| Cancel | Esc | Esc |

You can change any of these in Settings > Desktop app. A few tips from Anthropic's help page: if you tap the key too briefly, press it together with other keys, or have no microphone or internet access, nothing happens. With cleanup turned on, pressing Esc types your words exactly as spoken instead of the cleaned version. If there is nowhere to type, the result goes to your clipboard.

![A person using a laptop while holding a cappuccino](https://images.unsplash.com/photo-1545239351-ef35f43d514b?w=1200&q=80&auto=format&fit=crop)
*Photo by [Sincerely Media](https://unsplash.com/@sincerelymedia?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## Five ways to use it at work

**1. Answer email faster**
Select the message you received, hold the request keys, and say:
> "Reply saying Tuesday afternoon works better, and keep it friendly and short."

**2. Capture meeting notes before you forget them**
Open your notes app right after a meeting, hold the dictate key, and talk through what happened. With cleanup on, the filler words and false starts disappear.

**3. Turn a rambling update into a crisp one**
Select a draft status update and say:
> "Cut this to three bullet points and put the decision first."

**4. Adjust tone for a customer**
> "Rewrite the selected paragraph so it sounds warm and professional for a customer."

**5. Teach it your vocabulary**
In settings, add up to 30 **Words to recognize**, such as your company name, product names, and colleagues' names. This improves dictation accuracy for terms a general model would not expect.

## Where it doesn't work

Quick write will not type into terminals, password managers, password or other secure fields, non-text fields, or any app you add to your "never type into" list. In code editors, multi-line results come with a Copy button instead of being typed. It does not work in previews or embedded pages, and only plain dictation works inside artifacts and incognito chats. In Google Docs, Anthropic suggests pasting the text into the typing field. When Claude replaces selected text, the replacement is plain text, so bold formatting and links are lost. Managed work computers may restrict the feature entirely.

## What Anthropic keeps (and doesn't)

Privacy is the first question most people ask about a tool that listens. Here is what Anthropic's help center and launch coverage say:

- **Listening only while you hold the key.** Audio starts being sent about 0.7 seconds after you press and hold.
- **No screenshots.** Quick write doesn't capture your screen. If it needs to read text in a window you haven't selected, it asks first.
- **Audio isn't stored.** Plain dictated text isn't stored either, unless it was cleaned up or you asked Claude to work on it.
- **Requests are kept until you delete them.** You can review, delete, or export them under Settings > Privacy > Your data > Quick write. Full requests are kept for a limited time after deletion, and safety-flagged requests may be kept longer.
- **No training by default.** Dictation and requests aren't used to train models unless flagged for safety review.
- **Sensitive spots are skipped.** It is designed not to read password fields or private browser windows.
- **Usage still counts.** Requests don't show up in your chat history, but they do count toward your plan's usage limits.

If you handle confidential or regulated information, check your organization's AI policy and add sensitive apps to the never-type list before you start.

## Frequently asked questions

**Is Quick write free?**
Yes, the beta is available on the Free plan as well as Pro, Max, and Ultra. Team and Enterprise plans are not supported yet.

**Does it work on a phone?**
Quick write is a desktop feature for Mac, Windows, and Linux. On phones, the related live translation feature is available in beta for paid plans.

**Can I dictate in other languages?**
Dictation now supports 60 languages, with languages other than English in beta.

**What happens if I change my mind mid-sentence?**
With "Clean up dictation" turned on, Claude writes down what you meant in the end. Turn it off if you want a word-for-word transcript.

**Does it work on Linux with Wayland?**
Not yet. Linux support requires X11.

## The bottom line

Quick write is a small change with a big payoff for anyone who writes lots of short messages. Talking is faster than typing for most people, and the cleanup step removes the main downside of dictation. Try it on one inbox session today, keep an eye on the results before you hit send, and set up your never-type list so it stays out of the places it doesn't belong.

*Last updated: December 20, 2026. Quick write is in beta, so plans, shortcuts, and limits may change. Check Anthropic's help center for the latest.*
