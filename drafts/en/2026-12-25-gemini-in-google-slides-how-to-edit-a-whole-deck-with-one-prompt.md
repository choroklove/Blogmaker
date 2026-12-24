---
title: 'Gemini in Google Slides: How to Edit a Whole Deck With One Prompt, Without Losing Control'
description: Gemini can restyle, merge and update slides across an entire Google Slides deck. Learn who has access, the three-part prompt to use, eight examples to copy and a five-minute check.
labels:
- Google Slides
- Gemini
- Presentations
- Productivity
topic: Gemini in Google Slides whole-deck editing
language: en
created: '2026-12-25'
model: claude-opus-5-6
status: draft
source: google-trends
sources:
- https://workspaceupdates.googleblog.com/2026/10/edit-entire-presentations-with-gemini-in-Google-Slides.html
- https://support.google.com/docs/answer/16961475?hl=en
- https://support.google.com/docs/answer/17111393
- https://workspaceupdates.googleblog.com/2026/12/introducing-gemini-helium-in-google-workspace.html
- https://slideforge.io/blog/gemini-in-google-slides-whole-deck-edits
images:
- url: https://images.unsplash.com/photo-1758873268364-15bef4162221
  page: https://unsplash.com/photos/two-colleagues-collaborating-on-a-laptop-at-a-desk-tp_SwN8pC0A
  author: Vitaly Gariev
  source: Unsplash
---

Asking AI to fix one slide is easy. The tedious part is making the same change on the other 24. Gemini in Google Slides can now work across a whole presentation from a single prompt: matching a style, merging slides, or updating content from a file in Drive. Google announced it on October 30, and on December 18 it began moving these Slides features to its newer Gemini Helium model. Here's who can use it, how to ask, and how to stop it from changing things you wanted left alone.

![Two colleagues looking at a laptop together at a desk](https://images.unsplash.com/photo-1758873268364-15bef4162221?w=1200&q=80&auto=format&fit=crop)
*Photo by [Vitaly Gariev](https://unsplash.com/@silverkblack?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## Who can use it

| Requirement | Details |
|---|---|
| Work plans | Business Standard and Plus, Enterprise Standard and Plus |
| Personal plans | Google AI Pro and Ultra |
| Education | Google AI Pro for Education add-on |
| Device | Desktop only |
| Language | English only |

Personal accounts without a paid plan may get access through Google Workspace Experiments, a trusted tester program. Google offered higher limits as a promotion through at least December 1 and said per-user limits would follow. The help pages reviewed for this guide don't give a number. (Details as of writing; check for updates.)

## How to edit a whole deck

1. Open the presentation in Google Slides on a computer.
2. Save a safe point: **File > Version history > Name current version**.
3. Click **Ask Gemini** at the top right.
4. If the change depends on another file, click **Add sources**, then **Add from Drive**. You can also type **@** in the prompt to find it.
5. Describe the change and submit it.
6. Read the summary of changes in the side panel, then check the slides themselves.

Gemini decides which slides need changes and edits them directly. The result stays editable, and the edits count as yours, so Undo and version history both work.

## The three-part prompt that prevents surprises

Because Gemini picks the slides, a vague request can spread further than you meant. Include three parts:

- **Where:** slide numbers, or a type of element such as titles
- **What:** one change
- **What not to touch:** facts, order, speaker notes, or specific slides

Compare these two requests:

| Vague | Clear |
|---|---|
| "Make this deck better." | "On slides 2 to 9, shorten each bullet to 12 words or fewer. Don't change numbers, names, titles or slide order." |
| "Fix the formatting." | "Make all slide titles the same font size and color as slide 3. Don't change any wording." |

## Eight prompts to copy

**Style**

```
Make the titles on all slides match slide 3 in font, size and color.
Don't change any text.
```

```
Update this whole deck to match the style of @[reference deck].
Keep all wording, numbers and slide order the same.
```

**Length**

```
Summarize slides 5-7 into a single slide with three bullets.
Keep every figure exactly as written.
```

```
Split slide 8 into two slides: one for the problem, one for the plan.
Use only the text already on slide 8.
```

**Content**

```
Update the figures on slides 4 and 6 using @[quarterly sheet].
List each old and new number in your summary.
```

```
Add a closing slide with three decisions we need from this meeting.
Use only information already in the deck.
```

**Clarity**

```
Rewrite each slide title as a full-sentence takeaway.
Don't change the body text. Skip the title slide.
```

```
Replace jargon on slides 2-10 with plain English for new customers.
Don't change product names or legal text.
```

Replace the bracketed file names with your own, choosing the file from the **@** menu.

## Work in passes, not one giant prompt

It's tempting to ask for everything at once. Resist it. If one prompt changes the style, the wording and the structure, you can't easily keep the good part and undo the rest. This order works well:

1. **Structure:** merge, split or add slides.
2. **Content:** update the figures and text.
3. **Clarity:** tighten the wording.
4. **Style:** fonts, colors and consistency, last, so new slides get the same treatment.

Name a version after each pass. If the third one goes wrong, you lose one step rather than an hour.

## A five-minute check before you present

- Compare every number, date and name with the source document.
- Look at the slides you didn't mention. Did any of them change?
- Open **Sources** in the side panel to see which files Gemini used.
- Read the titles in order. Do they still tell the story you intended?
- Check that text is readable against its background and nothing overlaps.
- Run the slideshow once, because animations and layouts can look different at full screen.

If the deck contains confidential material, use your work account and follow your company's AI policy. Google also asks people not to include sensitive information in feedback, because reviewers may read it.

## When editing by hand is quicker

Use the theme builder when you only want to change a font or color across the deck. It's predictable and doesn't use any AI allowance. Edit by hand when one slide needs a small fix, or when the wording has been approved by legal and must not move at all.

Gemini is most useful when the change needs some reading, such as shortening bullets, turning topics into takeaways, or merging three overlapping slides.

## Frequently asked questions

**Can I undo what Gemini did?**
Yes. Use Undo right away, or restore an earlier version from version history.

**Can it create a presentation from nothing?**
Yes. Choose the presentation option on the Slides start screen, describe what you need, and review the outline before you approve it.

**Does it work on a phone or in other languages?**
Not at the moment. Google lists it as desktop only and English only.

**Why don't I see it?**
Your plan may not include it, or an administrator may have turned Gemini features off. Google's rollouts can also take more than 15 days.

**Will Gemini Helium change how I use it?**
You don't have to do anything. Google says people who already have access get the new model automatically.

## The bottom line

Treat Gemini like a fast assistant with editing rights: give it a location, one job and a list of things to leave alone. Try it first on a copy of an old deck. Ten minutes of practice there will tell you how much checking your real one needs.

*Last updated: December 25, 2026. Plans, limits and languages may change, so check Google's help page before you rely on this for a deadline.*
