---
title: 'How to Turn Off AI Overviews in Google and Bing: 4 Ways That Work in 2027'
description: Google has no off switch for AI Overviews, but Bing does. Four ways to see plain links again, with setup steps, limits and a Chrome shortcut to copy.
labels:
- Google Search
- AI Overviews
- Productivity
- How To
topic: Turn off AI Overviews
language: en
created: '2027-01-02'
model: claude-opus-5-6
status: draft
source: google-trends
sources:
- https://support.google.com/websearch/answer/14901683?hl=en
- https://www.eff.org/pages/just-links
- https://www.eff.org/deeplinks/2026/12/just-links-giving-you-control-over-ai-overviews
- https://www.elevenforum.com/t/your-choice-turn-ai-answers-on-or-off-in-bing.50829/
- https://blog.google/products-and-platforms/products/education/ai-products-controls/
- https://ppc.land/you-cant-turn-off-ai-search-heres-what-actually-works-on-10-engines/
images:
- url: https://images.unsplash.com/photo-1417733403748-83bbc7c05140
  page: https://unsplash.com/photos/person-using-laptop-gp8BLyaTaA0
  author: Thomas Lefebvre
  source: Unsplash
- url: https://images.unsplash.com/photo-1705579611598-e6d261d0107b
  page: https://unsplash.com/photos/a-person-holding-a-magnifying-glass-with-a-finger-on-it-ZJUG912sIW4
  author: ThisisEngineering
  source: Unsplash
---

Sometimes you just want the links. You're checking a statistic, looking for an original report or comparing a few sources, and an AI summary takes up the top of the page. Bing now gives you an off switch. Google doesn't, at least for most adults, but there are good ways around it. Here's what works as of early January 2027.

![A person typing on a laptop](https://images.unsplash.com/photo-1417733403748-83bbc7c05140?w=1200&q=80&auto=format&fit=crop)
*Photo by [Thomas Lefebvre](https://unsplash.com/@magellol?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## The short answer

| Method | Works on | Lasts? | Official? |
|---|---|---|---|
| Web filter | Google | One search at a time | Yes |
| `udm=14` shortcut | Google on desktop | Yes, once set up | No |
| Just the Links extension | Google and Bing | Yes, until you switch it off | No, made by the EFF |
| `-ai` after your search | Bing | One search at a time | Yes, on Bing |
| Bing AI Search Choice extension | Bing | Yes | Yes, in preview |

Search pages change often, so recheck these if something stops working.

## Option 1: Use Google's Web filter

Google's help page is blunt about AI Overviews: they're a core part of Search and can't be turned off. It does point to the **Web** filter, which shows only text links.

1. Search Google as usual.
2. Look at the row of filters under the search box.
3. Select **Web**. If you don't see it, open **More**.

This works on your phone too. The catch is that you have to do it for every search.

## Option 2: Make a Chrome shortcut that always opens Web results

You can jump straight to the Web filter by adding `udm=14` to a Google address. Google's help page doesn't mention this trick, so it could stop working someday. For now it's the best fix that doesn't need an extension.

1. In Chrome, open **Settings**, then **Search engine**.
2. Choose **Manage search engines and site search**.
3. Next to **Site search**, select **Add**.
4. Name it `Google Web` and use `w` as the shortcut.
5. Paste this into the URL field and save:

```
https://www.google.com/search?q=%s&udm=14
```

Now type `w` in the address bar, press Tab and search. If you like it, open the menu next to your new entry and make it your default. Menu names can vary a little between Chrome versions.

## Option 3: Install Just the Links

The Electronic Frontier Foundation, a digital rights nonprofit, released a free extension called **Just the Links** in December 2026. It changes the search address on Google and Bing so AI summaries don't load.

- **On a computer:** Chrome, Edge, Firefox, Safari, Brave and Vivaldi
- **On a phone:** Firefox for Android and Safari on iPhone
- **To pause it:** open the extension and click **Block AI Search Summaries**

It needs permission to access Google and Bing pages. The EFF says it doesn't collect or share your data. On Safari, you also have to turn it on in the extension settings.

Know the limits before you install it:

- It hides the summary only. AI-written pages can still show up in your results.
- In a private window where you're signed out, Google may ask you to solve a CAPTCHA.
- It relies on a workaround Google didn't design for opting out, so a change on Google's side could break it.

Use the store links at eff.org/pages/just-links so you don't end up with a copycat. On a work computer, ask IT first.

![A person holding a magnifying glass](https://images.unsplash.com/photo-1705579611598-e6d261d0107b?w=1200&q=80&auto=format&fit=crop)
*Photo by [ThisisEngineering](https://unsplash.com/@thisisengineering?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## Option 4: Turn AI answers off in Bing

Microsoft offers two ways to do this.

**For one search:** add `-ai` to the end, as in `best standing desk height -ai`.

**For every search:** install **Microsoft Bing AI Search Choice** from the Chrome Web Store or Edge Add-ons, then switch the toggle off. It's still in preview.

Read the fine print on that second one. Installing the extension also makes Bing your browser's default search engine. If you only use Bing now and then, stick with `-ai`.

## Does -ai work on Google?

Many people say it does, and you'll see it in lots of guides. Google doesn't list it as a way to remove AI Overviews. It may also change your results, because a minus sign normally tells Google to leave out pages containing that word. That's a problem if you're searching for something about AI. The Web filter is the safer choice.

## When an AI summary helps, and when to skip it

You don't have to pick a side. Match the view to the job.

| You're looking for | Better view |
|---|---|
| A number for a report | Links, then the original source |
| Medical, legal or tax information | Links, starting with official sites |
| A quick definition | Either one |
| A first look at a new topic | AI summary, then open its sources |
| Product reviews | Links, so you can judge who wrote them |

If you do use a summary at work, open the cited page and confirm the figure and its date before you repeat it.

A few search operators make the links-only view much stronger:

```
remote work statistics site:bls.gov
"four-day workweek" survey filetype:pdf
```

Don't put a space after the colon, or the operator won't work properly.

## What about kids and schools?

On December 16, 2026, Google said schools and parents will be able to choose a version of Search without AI Overviews, AI Mode or Lens. Schools will set it in their admin settings, and parents will use Family Link. Google says it will roll out in the coming months, so you may not see it yet. The announcement didn't include a similar setting for regular adult accounts.

## FAQ

**Will I lose maps and shopping results with the Web filter?**
Yes. It shows text links only. Switch back to **All**, or to Maps or Images, when you need them.

**Does any of this turn off AI Mode?**
No. AI Mode is a separate tab, so you can simply avoid opening it.

**Will hiding summaries make my results more accurate?**
Not by itself. You'll still need to judge each source. You'll just see the sources first.

**Should I switch search engines instead?**
You could. DuckDuckGo lets you turn its AI features off in settings. Try it for a week before you change your default.

## The bottom line

Start with the Web filter today, since it takes one click. If you find yourself using it all the time, set up the `w` shortcut or install Just the Links. You can always bring the summaries back when you want them.

*Current as of January 2, 2027.*
