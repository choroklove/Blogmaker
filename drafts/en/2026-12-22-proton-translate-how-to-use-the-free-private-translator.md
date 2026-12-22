---
title: 'Proton Translate: How to Use the Free, Private AI Translator, With Limits and Privacy Explained'
description: Proton's new translator handles text, images and documents in 75 languages with no account required. See the character limits, how the encryption works, the best settings and when to use something else.
labels:
- Proton Translate
- Translation
- Privacy
- AI Tools
topic: Proton Translate
language: en
created: '2026-12-22'
model: claude-opus-5-6
status: draft
source: google-trends
sources:
- https://proton.me/blog/proton-translate
- https://techcrunch.com/2026/12/21/proton-takes-on-google-translate-with-a-privacy-focused-translation-service/
- https://cyberinsider.com/proton-translate-private-ai-translation-service/
- https://www.it-connect.tech/proton-translate-the-free-no-logs-translator-taking-on-google-translate-and-deepl/
images:
- url: https://images.unsplash.com/photo-1451226428352-cf66bf8a0317
  page: https://unsplash.com/photos/focus-dictionary-index-page-ywqa9IZB-dU
  author: sunday Choi
  source: Unsplash
- url: https://images.unsplash.com/photo-1614064641938-3bbee52942c7
  page: https://unsplash.com/photos/red-padlock-on-black-computer-keyboard-mT7lXZPjk7U
  author: FlyD
  source: Unsplash
---

Pasting a contract clause or a medical letter into a free translator is easy to do and easy to regret, because you may not know who keeps the text. Proton, the Swiss company behind Proton Mail, launched its own answer on December 21. Proton Translate is a free web translator that covers 75 languages, works without an account, and, according to the company, keeps no server-side logs of what you translate. Here's how to use it, what the limits are, and what "private" does and doesn't mean.

![A close-up of the index page of a dictionary](https://images.unsplash.com/photo-1451226428352-cf66bf8a0317?w=1200&q=80&auto=format&fit=crop)
*Photo by [sunday Choi](https://unsplash.com/@gosunday85?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## What Proton Translate can handle

The service runs in your browser at translate.proton.me. You can give it:

- typed or pasted text
- photos and other images that contain text
- documents, including PDF, Word and PowerPoint files, plus plain text and Markdown
- your voice, through dictation that shows a transcription and its translation

It detects the source language for you. Translated documents appear beside the original with the layout kept, which makes it easier to compare the two. It's powered by Lumo, Proton's AI assistant.

## Free limits at a glance (as of writing, check for updates)

| How you use it | Characters per translation |
|---|---|
| No account | 2,000 |
| Free Proton account | 5,000 |
| Any paid Proton plan | 10,000 |

Two thousand characters is around 300 to 350 English words, enough for most emails. Rate limits also apply to prevent abuse. For longer text, translate one section at a time and break at headings, not in the middle of a paragraph.

## How to get a good translation in five steps

1. Open translate.proton.me and paste your text, or add an image or document.
2. Check that the detected source language is right, then choose the target language.
3. Pick a speed. The quick mode suits everyday text. **Careful** mode takes longer and is meant for more accurate results.
4. Open the style options. Choose literal or natural wording, and formal or informal tone.
5. Add a short note about context, then review the result against the original.

### Context notes worth copying

Short words often have several meanings, and a sentence of context can settle which one you want. Try notes like these:

```
Email to a supplier I've worked with for years. Polite but friendly.
```

```
Label text for a kitchen appliance. Keep it short. Do not translate model names.
```

```
Rental agreement. Prefer literal wording. "Deposit" means security deposit.
```

Some languages also change with the gender of the speaker or the listener. There's a setting for that, so use it when you write to one specific person.

## How the privacy part works

![A red padlock on a black computer keyboard](https://images.unsplash.com/photo-1614064641938-3bbee52942c7?w=1200&q=80&auto=format&fit=crop)
*Photo by [FlyD](https://unsplash.com/@flyd2069?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

Based on Proton's description and press coverage, this is what happens to your text:

1. Your browser encrypts it before it leaves your device.
2. Proton's server decrypts it to do the translation.
3. The result is encrypted again and sent back, and your browser decrypts it.

Proton says it keeps no server-side logs of requests and doesn't use your content to train AI. Documents are held in memory for the session and aren't written to disk. Processing takes place in Switzerland and elsewhere in Europe.

Notice step two. The server has to read the text in order to translate it, so this isn't the same as end-to-end encryption between two people. You're relying on Proton's policy and design for that moment. For many people that's a clear improvement on a service whose terms allow broader use of their data, but it isn't the same as translating offline.

## Proton Translate or your current translator?

| Your situation | A sensible choice |
|---|---|
| Personal letters, contracts, internal notes | Proton Translate, if your workplace allows it |
| Traveling without a data connection | An app with offline language packs |
| Pointing your phone at signs and menus | A dedicated mobile app, since Proton's is web only |
| Certified documents for a court or visa | A certified human translator |
| Company files covered by a policy | Whatever tool your IT team has approved |

A privacy-friendly service still counts as an outside service. Ask before you upload customer or company data.

## Check these before you send

- **Numbers, dates and currency.** Compare them one by one with the original.
- **Names and product terms.** Make sure they weren't translated by mistake.
- **Negatives.** A dropped "not" can reverse a clause.
- **Tone.** For an important email, translate the result back into your language and see if the meaning holds.

For legal, medical or financial text, treat the output as a way to understand the document, and have a professional handle the version that counts.

## For developers

Proton also introduced a translation API. It's compatible with the Google Translate and DeepL APIs, and coverage says switching mostly means changing the server address and key. It costs $5 per million characters, paid from the same credit balance as the Lumo API. One report says access requires Lumo Ultra, a Lumo business plan or Proton Visionary, so confirm that before you plan a migration.

## Frequently asked questions

**Is Proton Translate really free?**
Yes, within the per-translation limits above. You can use it without signing up.

**Is there a mobile app?**
Not yet. It's web only, and Proton says apps may follow if enough people want them. The site opens in a phone browser.

**Does it support my language?**
Proton says it covers 75 languages. The launch coverage doesn't include the full list, so check the language menu on the site.

**Does Proton use my translations to train AI?**
Proton says it doesn't.

**Is it more accurate than Google Translate or DeepL?**
There isn't enough independent testing yet to say. Run a paragraph you know well through each one and compare.

## The bottom line

Proton Translate is worth a bookmark for text you'd rather not hand to a service that might keep it. Use Careful mode for anything important, add a line of context, and check the numbers yourself. Keep an offline app for travel and a professional for documents with legal weight.

*Last updated: December 22, 2026. The service launched on December 21, so limits, languages and platforms may change. Check Proton's site for current details.*
