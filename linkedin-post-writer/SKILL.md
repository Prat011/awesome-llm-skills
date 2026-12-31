---
name: linkedin-post-writer
description: >-
  Draft a LinkedIn post in the author's voice, choosing the format and angle from the
  author's own past results when they supply post history, with a sensible fallback when
  they do not. Adds cadence and small-audience guidance. Use when the user says "write a
  post", "draft a LinkedIn post", or pastes notes to turn into a post.
---

# LinkedIn Post Writer

Adapted from `post-writer` in charlie947/social-media-skills (MIT, Copyright (c) 2026
Charlie Hills). License text in [licenses/](licenses/).

## Before you start

- Deliver the finished result in the same reply whenever the user has given you the main
  input. Ask one question only if that essential input is missing; otherwise use the
  fallbacks below.
- Use only the facts the user supplies about their business. You may suggest general
  tips, but do not present them as the user's practices, results, or customer experiences.
  Use a `{{placeholder}}` for an essential missing fact, or rewrite around it.
- Take a history the user shares as their own unless the data shows different accounts.
  If it does, analyse each account separately.
- Use the same engagement metric for every post. Add an optional metric only if every
  compared post has it. If a needed count is missing, exclude that post from the
  calculation and say so. If the median is zero, report raw counts instead of ratios.
- If no pattern reaches the repeatable-winner threshold, say so. Then point out any
  format or topic that is consistently above the account's median, labelled as a steady
  strength rather than a repeatable winner.
- Cadence = number of posts / number of weeks from the first to the last date, counting
  both days. Compare busy and quiet periods only if there is enough variation.
- If the history contains only first lines, use them for hooks and topics; do not judge
  full-post length, endings, or voice from them alone.
- In this pack, the first four categories are B2B SaaS, AI/indie founders, consumer apps
  and e-commerce/DTC. The five new categories are agencies and B2B consultants, local and
  home services, creators and coaches, real estate and short-term rentals, and fitness and
  wellness. When you show research to the user, describe it in plain words rather than
  repeating bracketed labels.
- Keep the response concise and tailored to the user's details. State the basis
  (history-based or editorial) once at the top and wherever the basis changes.

## Inputs

- Topic, or notes / transcript / bullet points to turn into a post.
- Voice: `voice.md` and `about-me.md` if present, otherwise 3 or more of the author's
  own posts. If nothing is available, write in a plain, direct voice and say so.
- Optional: post history with engagement counts (pasted, CSV, or analytics export),
  planned format, follower count, business category.

No paid scraper is needed. Work from what the user supplies.

## Step 1. Learn what works for this author

If history is supplied, run the same normalisation as the post scorer:

- ratio = post engagement / author's median engagement;
- formats kept separate: text-only, single-image, multi-image, PDF document, video,
  article/link card, poll;
- repeatable winner = format, hook type or topic in 3 or more posts at 2x+ the median.

Pick the angle and format from repeatable winners. If history has fewer than 8 posts,
treat patterns as hints.

If there is no history, use the fallback: default to a single image with a specific
caption unless the idea clearly needs steps (PDF document or multi-image) or motion
(video). [heuristic; LinkedIn single-image led in the first four categories at 1.12x (1,194 posts, 98 accounts), narrowly ahead of multi-image 1.05x (322 posts, 80 accounts) and video 1.04x (1,457 posts, 91 accounts). In the five new categories, single images beat video for 27 of 29 comparable accounts.]

## Step 2. Plan

Choose the best angle and write the post right away. List one alternative angle in a
single line after the post. If the user wants options first, show 2 or 3 angles.
If the history has no repeatable winner, use a steady strength or the fallback.

For company pages, favour product proof, customer stories, milestones and hiring. For
personal profiles, favour first-hand lessons, numbers and opinions. [heuristic]

## Step 3. Write

- Match the author's voice and rhythm.
- First line: specific and concrete. Questions are fine when they are genuine.
- Keep the post scannable on mobile: short paragraphs, one idea per line group.
- Length follows the author's top posts when full text exists; otherwise 120 to 300 words,
  or shorter if the supplied facts don't support more. [heuristic]
- Hashtags: use a few relevant ones if they fit the author and the topic. They are optional. [heuristic; LinkedIn posts with hashtags (520 posts, 60 accounts) and without (3,585 posts) both scored 1.00x, and with-hashtag posts did better for 65% of 34 accounts that posted both]
- Links: put the main point in the post itself, and add a link only where it helps the reader. LinkedIn article/link posts scored 0.75x (374 posts, 67 accounts), vs 1.12x for single images (1,194 posts, 98 accounts). [evidence: first four categories, within-account; links written in the body were not reported separately]
- Never invent numbers, customers or results. Use `{{your number}}` placeholders.
- End with the author's usual call to action, or a genuine question.

Output the post in a plain code block, then 2 or 3 sentences explaining the format and
angle choice, labelled history-based or fallback.

## Step 4. Cadence note

Add one short note after the draft:

- Suggest a weekly rhythm the author can keep, based on their current posts/week. At
  about one post a week, suggest keeping that pace or adding one post only if sustainable.
- If the account is small (under about 5,000 followers or median engagement under 20),
  warn that one strong post rarely changes results on its own. Consistency over several
  weeks, plus commenting on relevant larger accounts, matters more than any single post.
   [heuristic]
- If the author posts less than once a week, suggest raising to a sustainable 2 to 3 per
  week before judging formats. [heuristic]

## Category notes

Read `references/category-notes.md` and add the matching note in one or two lines.

## Rules

- Do not add irrelevant hashtags, and follow the author's preference if they avoid them.
- Do not invent facts.
- Label history-based vs fallback choices.
- This skill drafts. It does not post anything.

## Evidence reference

See `references/evidence-2026.md` for the 2026 findings, sample sizes and limitations.

If the reference files are not available (for example, when this skill was pasted into a chat on its own), skip the category note and rely on the guidance in this skill.

---

by [RadarPost.ai](https://radarpost.ai)
