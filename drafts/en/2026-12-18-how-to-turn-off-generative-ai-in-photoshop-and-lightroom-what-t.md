---
title: "How to Turn Off Generative AI in Photoshop and Lightroom: What the New Switch Does and Doesn't Do"
description: "Adobe added an 'Enable generative AI features' switch to Photoshop 28.1, Lightroom Classic 16.1, and Lightroom 10.1. Here are the steps, what gets disabled, what keeps working, and why teams and freelancers may want it."
labels: [Adobe Photoshop, Lightroom, generative AI, AI policy, creative tools]
topic: Adobe generative AI off switch
language: en
created: '2026-12-18'
model: claude-opus-5-5
status: draft
source: google-trends
sources:
  - https://blog.adobe.com/en/publish/2026/12/16/expanding-choice-control-transparency-over-generative-ai-across-creative-cloud
  - https://thetechhacker.com/news/photoshop-lightroom-turn-off-generative-ai/
images:
  - url: https://images.unsplash.com/photo-1791197738079-d25b54cd42dc
    page: https://unsplash.com/photos/laptop-with-photo-editing-workspace-K8LBiiWuoA8
    author: Rodrigo Rodrigues | WOLF Λ R T
    source: Unsplash
  - url: https://images.unsplash.com/photo-1515378791036-0648a3ef77b2
    page: https://unsplash.com/photos/Hcfwew744z4
    author: Christin Hume
    source: Unsplash
---

For a lot of photographers, designers, and the companies that hire them, the most-requested AI feature this year wasn't a new one. It was a way to switch AI off. On December 16, Adobe delivered: Photoshop and Lightroom now have a single setting that disables their generative AI tools. Searches for how to turn off generative AI in Photoshop jumped right after the update. This guide covers exactly where the switch is, what it turns off, what it leaves alone, and how to use it as part of a clear AI policy for your work.

![A laptop showing photo editing software next to a tablet on a wooden desk](https://images.unsplash.com/photo-1791197738079-d25b54cd42dc?w=1200&q=80&auto=format&fit=crop)
*Photo by [Rodrigo Rodrigues | WOLF Λ R T](https://unsplash.com/@wolfart32?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## What Adobe changed

Adobe added a checkbox called **"Enable generative AI features"** to the Preferences of three apps. It's turned on by default, and unchecking it disables every feature powered by a generative AI model.

| App | Version you need | Platforms |
|---|---|---|
| Photoshop | 28.1 | Desktop and web |
| Lightroom Classic | 16.1 | Desktop |
| Lightroom | 10.1 | Desktop and web |

Adobe had already added a similar option to Adobe Camera Raw earlier in 2026. Mobile apps aren't covered yet. (As of writing; check the latest availability.)

## Step by step: turning it off

### Photoshop 28.1

1. Update Photoshop through the Creative Cloud app.
2. Open **Preferences** (Photoshop > Settings on Mac, Edit > Preferences on Windows).
3. Click **Generative AI** in the left-hand list.
4. Uncheck **Enable generative AI features**.
5. Confirm that Generative Fill and Generative Expand now appear grayed out.

### Lightroom Classic 16.1 and Lightroom 10.1

1. Update the app.
2. Open **Preferences**.
3. Find and uncheck **Enable generative AI features**.
4. Check that Generative Remove is grayed out or hidden. Depending on where a feature appears, Lightroom either grays it out or removes it from view.

You can turn the setting back on at any time by checking the box again.

## What gets turned off and what keeps working

This is the part that confuses people, because not every "AI" feature is "generative AI" in Adobe's definition.

| Turned off | Still works |
|---|---|
| Generative Fill (Photoshop) | Select Subject (Photoshop) |
| Generative Expand (Photoshop) | Masking (Lightroom) |
| Generative Remove (Lightroom) | Your regular editing tools |
| Other features powered by generative models | Non-generative AI features |

The rule of thumb: tools that **create new pixels** from a model are turned off. Tools that **analyze** your photo, such as finding the subject or building a mask, keep working.

## Three limits you should know

1. **Existing metadata stays.** Turning the switch off doesn't remove generative AI metadata already attached to files or imported content.
2. **Plugins are separate.** Third-party plugins can still use their own generative features. Check each plugin on its own terms.
3. **It's all or nothing for now.** You can't keep Generative Remove while disabling Generative Fill. Adobe says finer controls are on the way.

![A person working on a laptop at a desk](https://images.unsplash.com/photo-1515378791036-0648a3ef77b2?w=1200&q=80&auto=format&fit=crop)
*Photo by [Christin Hume](https://unsplash.com/@christinhumephoto?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## Why this matters for freelancers and teams

Many clients, especially in news and documentary work, now have strict rules about AI-altered images. TheTechHacker reported, citing TechCrunch, that The New York Times asked its freelance photographers not to use the latest Photoshop version because of its generative features. A single switch makes it much easier to prove to a client, or to yourself, that an image was edited without generative tools.

On the other side, generative tools are hugely popular. Adobe says Generative Fill is one of the five most-used Photoshop features, and that nearly a third of Lightroom users use its generative AI features. The new setting doesn't take anything away from those users; the default is still on.

### A simple AI policy you can copy

If you run a small studio or work with several clients, write down something like this and share it:

- **Client-facing documentary or news work:** generative AI switched off in Photoshop and Lightroom; plugins reviewed before use.
- **Marketing and concept work:** generative AI allowed, but every generated element noted in the project file.
- **Before delivery:** check Content Credentials on the final export and keep the original raw files.

Adobe says its generative tools automatically attach C2PA metadata showing that AI was used, as part of its Content Credentials work. Platforms, not Adobe, decide whether that shows up as an "AI" label when your work is posted online.

## What's coming next

Adobe outlined a timeline for the rest of Creative Cloud:

- **January:** Illustrator and InDesign get the same setting.
- **Spring:** Premiere and After Effects.
- **Later:** web and mobile versions, plus clearer naming that shows which features use generative AI.
- **Planned:** more granular controls over individual features, and admin controls so companies can manage generative AI per Creative Cloud app.

Adobe itself says this release covers only part of what users asked for, so expect more changes in 2027.

## Frequently asked questions

**Where is the generative AI setting in Photoshop?**
In Preferences, under Generative AI. Uncheck "Enable generative AI features." You need Photoshop 28.1 or later.

**Will Select Subject stop working?**
No. Adobe doesn't classify Select Subject or Lightroom's Masking as generative, so they keep working.

**Does turning it off remove AI labels from my old files?**
No. Existing generative AI metadata in files stays as it is.

**Can my company enforce this for everyone?**
Not yet from a central console. Adobe says enterprise admin controls are planned. For now, each user changes the setting in their own app.

**Is it available on Photoshop for iPad or Lightroom mobile?**
Not at launch. Adobe says web and mobile are planned.

## The bottom line

The new switch gives you a clean, visible way to say "no generative AI in this edit." If your clients or your own standards require AI-free images, update to Photoshop 28.1 and Lightroom Classic 16.1 or Lightroom 10.1, uncheck the box, and remember to review your plugins separately.

*Last updated: December 18, 2026. Versions, features, and timelines may change, so check Adobe's latest information.*
