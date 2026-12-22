---
title: 'Claude 3D Builds: How to Design a Real Object by Describing It, Then Print or Build It'
description: Claude can now turn a description, photo or sketch into an editable 3D model. Here's who can use the beta, how to write a good first prompt, which file to export, and what the stress test can't tell you.
labels:
- Claude
- 3D Printing
- AI Tools
- How-To
topic: Claude 3D Builds
language: en
created: '2026-12-22'
model: claude-opus-5-6
status: draft
source: google-trends
sources:
- https://support.claude.com/en/articles/19151300-get-started-with-claude-3d-builds
- https://claude.com/changelog/design-3d-parts-in-claude
- https://venturebeat.com/technology/anthropic-launches-claude-opus-5-6-and-sonnet-5-6-at-flat-api-prices-debuts-claude-3d-builds-and-new-multi-agent-constitution
- https://roo.beehiiv.com/p/claude-3d-builds
images:
- url: https://images.unsplash.com/photo-1758387933125-5ac945b4e2cd
  page: https://unsplash.com/photos/close-up-of-a-3d-printer-in-operation-IrpcG2ZcOuM
  author: Jakub Żerdzicki
  source: Unsplash
- url: https://images.unsplash.com/photo-1760446410459-65325b72ef59
  page: https://unsplash.com/photos/3d-printer-with-filament-and-printed-objects-on-desk-PTttkdv-Kfk
  author: Snapmaker 3D Printer
  source: Unsplash
---

You need a cable clip for a desk that's 28 millimeters thick, or a divider for one oddly shaped drawer. Until now you either searched for a model that almost fit or learned CAD software. On December 21, Anthropic released Claude 3D Builds, a beta feature that takes a description, photo or sketch and produces a 3D model you can adjust, test and export. This guide covers who gets it, how to ask for a part that fits the first time, and where to be careful.

![A close-up of a 3D printer building an object under colorful light](https://images.unsplash.com/photo-1758387933125-5ac945b4e2cd?w=1200&q=80&auto=format&fit=crop)
*Photo by [Jakub Żerdzicki](https://unsplash.com/@jakubzerdzicki?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

## What 3D Builds does

The feature covers three stages, and you can stop after any of them.

- **Design.** Start from text, a photo, a sketch or an existing CAD file. Claude returns a 3D model, and you ask for changes in chat or edit it directly.
- **Test.** Run a physics simulation, or ask for a stress test that estimates where a part might bend or break.
- **Build.** Get a parts list and step-by-step instructions, plus files for a printer or another CAD program.

You don't need a 3D printer. Claude can also plan things made from wood, card or other materials, including templates you print on paper, cut out and trace.

## Who can use it (as of writing, check for updates)

| Item | Details |
|---|---|
| Plans | Pro, Max and Ultra |
| Where | Web, Claude Desktop, iOS and Android |
| Best experience | Web or desktop, according to Anthropic |
| Apple requirement | iOS or Safari 26.2 or later |
| Setting to turn on | Code execution and file creation, under Settings > Capabilities |
| Interface language | English, though you can chat in other languages |

It counts toward your normal plan usage, and Anthropic says it uses more than a typical chat. Start with something small.

## Your first design in six steps

1. Open Settings > Capabilities and turn on code execution and file creation.
2. In a chat, ask Claude to use 3D Builds. You can also open Artifacts in the sidebar, select **+** and choose 3D Builds.
3. Describe the object: what it's for, the sizes that matter and how you'll make it.
4. Answer Claude's questions, which may cover your printer or tools. The first version takes several minutes.
5. Check the measurements, then ask for changes or use the editing tools.
6. Open **Build it** for the parts list and files.

### A prompt you can copy

```
Use 3D Builds to design a cable clip for my desk.
Purpose: hold two USB-C cables at the edge of the desk.
Fixed sizes: the desk is 28 mm thick. Each cable is 4 mm wide.
How I'll make it: 3D printer, PLA, 0.4 mm nozzle.
Must have: removable without tools, no sharp corners.
Before you design it, ask me about anything that would change the shape.
```

The last line matters most. A question about cable direction is much cheaper than a second print.

### Changing it afterward

You can mark a spot and describe an edit there, type exact part sizes, reshape a part by hand, or measure a distance. A section view cuts through the model so you can see wall thickness, and an exploded view separates the parts. Earlier versions are kept, so you can go back if a change makes things worse.

## Which file should you export?

![A desktop 3D printer with filament spools and printed models on a desk](https://images.unsplash.com/photo-1760446410459-65325b72ef59?w=1200&q=80&auto=format&fit=crop)
*Photo by [Snapmaker 3D Printer](https://unsplash.com/@snapmaker_official?utm_source=blogmaker&utm_medium=referral) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*

Go to Share > Export and pick a format based on what happens next.

| Format | Use it for | Keep in mind |
|---|---|---|
| 3MF | 3D printing | Keeps colors and print settings |
| STL | Almost any 3D program or a print service | Shape only |
| STEP | Continuing in other CAD software | No design history, and it may contain data from parts you deleted |

If the design is confidential, that STEP detail is worth remembering. Send an STL or 3MF instead. You can also bring files in: STEP, STL, 3MF and OBJ can be dragged into a design, with STEP files up to 400 MB.

## Check these before you print

1. Measure the real object again and compare it with the model.
2. Use the section view to look for walls thinner than your nozzle.
3. Leave a gap where parts slide together. One hands-on guide suggests about 0.2 to 0.4 mm, depending on your printer.
4. Open the file in your slicer, then look at supports and warnings.
5. For a multi-part design, print the piece that has to fit first.

## What the stress test can't tell you

The stress test is an estimate. Anthropic says it checks one part at a time and doesn't account for joints, tipping, impacts or how the inside of a print is filled. A clip or a drawer divider is a fine use. A wall shelf over a bed, a child's seat or a vehicle part is not something to approve from a simulation. If someone could get hurt when it fails, have a qualified person review it and test the real thing.

Claude also declines weapons and weapon parts, including props and replicas, and it won't recreate copyrighted characters.

## Three good starter projects

- **Drawer divider.** Simple shapes, easy to measure, and a small mistake costs little plastic.
- **Plant labels.** A quick way to learn text, thickness and color.
- **Under-window bookshelf.** No printer needed. Ask for a cut list, a shopping list and assembly steps, then have someone experienced check the load.

## Frequently asked questions

**Is 3D Builds on the Free plan?**
No. As of writing, the beta is for Pro, Max and Ultra.

**Do I need a 3D printer?**
No. You can use printable templates, build in wood or other materials, or send an STL to a print service.

**Can I edit a model I already have?**
Yes. Drag in a STEP, STL, 3MF or OBJ file. Other CAD formats need to be exported to STEP first.

**Can people I share with download the file?**
Not directly. Viewers can't export, but they may be able to copy and change the design if they have 3D Builds themselves.

**Does it work on a phone?**
Yes, although large designs can be slow or fail there. A computer is the better choice.

## The bottom line

3D Builds is most useful for small, specific objects that nobody sells in your size. Give it exact measurements, say how you'll make the part, let it ask questions, and check the numbers before you print. Treat the stress test as an early warning and not as approval.

*Last updated: December 22, 2026. 3D Builds is in beta, so plans, formats and limits may change. Check Anthropic's help center for current details.*
