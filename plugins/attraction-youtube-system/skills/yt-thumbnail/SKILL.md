---
name: yt-thumbnail
description: >
  The thumbnail brief for the Agent Attraction YouTube System (Week 5) — for Higgsfield, where
  the cohort's members make their thumbnails; writes the directions, never the image. PART 3 of every
  video's one package, written with the video by the script skill; by phrase on its own. From the
  title, the kind of video and the face it drafts three directions — for each the 3 to 5 words on it
  (never the title's), the expression and which of the member's own photos to upload, and the backdrop
  as one ready to paste Higgsfield prompt (16:9, 1280×720, clear space for the words) — checks them
  against lesson 97's rules silently, and names the one to make first; 2 and 3 are spares so YouTube
  can test three. Trigger on: "my thumbnail brief", "thumbnail for my attraction video",
  "thumbnail brief for my agent video", "thumbnail for my agent interview", "thumbnail for my
  model breakdown for agents", "my thumbnail is done".
---

# The Thumbnail — the two most overlooked, most important components (`08-youtube/97`)

If they don't click, they don't watch; the thumbnail and the title are the first impression that decides
whether anyone ever sees the member's leadership. This skill writes the directions; **the member makes the thumbnail
in Higgsfield** (the owner, 2026-11-14: the cohort's members make their thumbnails there): they upload their own
photo, paste the backdrop, add the words. Apply `${CLAUDE_PLUGIN_ROOT}/shared/house-rules.md` and
`${CLAUDE_PLUGIN_ROOT}/shared/brain-contract.md`. Read `references/swipe-file-patterns.md` at Step 2 (not before).

**Where this lives (Mike, 2026-12-01: one document per video).** The thumbnail is **PART 3 of the video's one
package, `Video — [title]`** — written in the same run as the script by `yt-script` Step 6 (inside `yt-make-video`,
the Monday Kickoff and the setup sitting), on the layout in
`${CLAUDE_PLUGIN_ROOT}/skills/yt-script/references/script-format.md` → PART 3. It is never a separate step the
member has to ask for, never a document of its own. On the card it is **🖼 THUMBNAIL**. This skill holds the METHOD;
its output goes into that document and that section.

**Week 5 rules that bind every set of directions** (the owner's rulings of 2026-11-14 and Mike's of 2026-12-01 —
where older text disagrees, these win):
- **Three directions, each carrying exactly three things** — **the words on it** (3 to 5, never the title's), **the
  expression** and which of the member's own photos to upload, and **the backdrop** (one paragraph to paste into
  Higgsfield: the scene, the member's expression, the background, the brand's colours in plain words, a 16:9
  frame at 1280×720 with clear space where the words go) — **and the one to make first** (direction 1; 2 and 3
  are spares for YouTube's test). **One line of why for each direction may reach the chat; the scoring is silent**
  — a member never reads a score, a criterion or a rubric; nothing of it goes in the document.
- **The directions are for Higgsfield and nowhere else** — not a design project, not a design canvas. (The channel
  BANNER is a different thing: it comes with the Week 3 brand kit — `launch-agent-attraction-youtube`.)
- **Member-facing words:** Week 5; "your thumbnail brief" / "your three thumbnails"; plain and warm; never a
  skill id or a file path in a sentence to the member; never lane, bucket, pillar, packaging, "swipe file", "sheet"
  or CTR ("how many people click") in the chat or in the document.

> **Part of the video package.** Normally `yt-script` Step 6, in the same run as the script (before filming, so the
> member can film the expression). Standalone works too, with nothing asked: the video is the title the member
> typed, or this week's row on the plan — say which in one line; the kind of video and any guest are read from that
> row and the interview pipeline; the output is written into that video's `Video — [title]` as PART 3 (a video with
> no package yet → the document is created with PART 3 and a one-line PART 1, *"filmed without a script"*). A PART 3
> already in the package stands unless the title changed — check it, never rewrite it.

## Step 1 — Gather (from the chat and the Brain, never re-asked)
- The chosen **title**, the **bucket** (Problem · Situation · Future · Interview · Model — worked out silently; a
  bucket word is never printed or said), the **avatar** (the type of agent, in plain words), and the emotion the
  title carries (fear to avoid or outcome to reach — `97`).
- `identity/brand-visual.md` — the Final kit (Week 3): the colour pairings (named in plain words in the backdrop,
  the hex in brackets), the headshot set and which expressions exist, the logo rule. No Final kit yet (the Week 3
  brand chat has not run) → the backdrops say "a plain dark background, no accent colour", the photo is "your best
  recent headshot", and one line says it once at the close — *"Your thumbnails use a plain dark background for now
  — say 'my attraction brand direction' and your colours go on the next video."* (inside `yt-script`,
  `yt-make-video` or the Kickoff that run says it and this skill stays silent) — never a detour to build the brand
  first.
- **Photos from film day on file?** When the member took the five on their filming day (a big smile · surprised ·
  serious · pointing left · pointing right) — name them by what they show ("your surprised photo from film day"),
  and choose from those five: concern → serious · confidence → pointing · delight → big smile. Never "take this one
  first" for a member who took all five.
- `identity/compliance.md` — the first line, `Status:` (Compliance, below), then the brokerage logo rule and name
  display, and the AI-likeness rule: a thumbnail Higgsfield makes from the member's own photo is an AI-made picture
  of them — apply the file's AI-likeness line as written (and the platform's own label rule), and put it on the
  rules line of PART 3 when a disclosure is asked for.
- For an interview: the guest's name as written and their consent (from `memory/interview-pipeline.md`); a guest's
  photo is uploaded only with that consent.

## Step 2 — Three directions, each on one idea (worked out silently — one line each may reach the chat)
Read `references/swipe-file-patterns.md`. Draft three directions; each one settles:
- **The words** (3–5, NOT the title's words — `97`): the curiosity, the emotion, or the clarity angle.
- **The expression:** which headshot family (concern · surprise · confidence · delight), eyes toward the words.
- **The backdrop:** face position and size (~a third of the frame), the text block, one supporting element max
  (the guest's face for interviews; a map or product only when it supports the title without repeating it); the
  Final kit pairing with the highest contrast; text on the background, never on the face.
- **The feeling the viewer gets:** "this is me, I need to watch this" in one line.

Bucket defaults: **Interview** → two faces, the guest's transformation in their own stated words ("FIRST DEAL ·
PART-TIME" — never a number or an income word they did not state) ·
**Model** → one face, the question word ("WORTH IT?", "READ THIS FIRST") · **Problem** → concern face, the
mistake named · **Situation** → "this is you" phrasing · **Future** → confident face, the outcome.

## Step 3 — Score against the patterns (silently — the member never sees a score)
Score each direction 0–2 on: curiosity · emotion · clarity · text differs from the title · 3–5 words ·
expression matches · contrast · simplicity · mobile legibility (9 criteria, 18 max) — a working step, never
printed. The winner is direction 1 — the one to make first; keep all three (YouTube's Test & Compare runs three —
`97`). **What may reach the chat:** one line a thumbnail, direction 1 first — *"1 (make this first): [the words] —
[the expression], [one plain reason]."* — no numbers, no criteria, no "where it lost points". Nothing is said to
the member about the swipe file; never claim a pattern the reference does not hold. Neither the scores nor the why
ever go in the document.

## Step 4 — PART 3 THE THUMBNAIL (paste-ready, for Higgsfield)
Write the block exactly as `script-format.md`'s PART 3 prints it (everything inside `{…}` is a note to the writer
and is never printed) — into `Video — [title]`'s PART 3 and, when they have the board, the card's **🖼 THUMBNAIL**
section (the package's writer writes the card; replaced in place, never stacked). The finished thumbnails come back
from Higgsfield into the same video folder (the member drops them in — the Brain's drive map puts a video's
thumbnails next to its script, never in a Graphics folder).
```
PART 3 — THE THUMBNAIL   (for Higgsfield, where you make your thumbnails: upload your photo, paste the backdrop, add the words)
Make thumbnail 1 first. Thumbnails 2 and 3 are spares — make them only if you want YouTube to test three.
All three: a 16:9 frame at 1280×720 · your face about a third of the frame · the words differ from the title · readable on a phone.

1 — MAKE THIS ONE FIRST
The words on it:    {3–5 words — never the title's}
Your expression:    {the expression — upload: {which photo — named as it is in their Brand folder, or "your {expression} photo from film day"; the expression missing → "take this one first: {the expression to shoot}"}}
The backdrop — paste this into Higgsfield:
{one paragraph the member pastes as it is: the scene · the person in the uploaded photo, their expression · where they sit in the frame (about a third, left or right, eyes toward the open side) · the background and one supporting element at most · the brand's colours in plain words (the hex in brackets) · "16:9 frame, 1280×720, clear space on the {side} for text, no text in the image"}

2
The words on it:    {…}
Your expression:    {…}
The backdrop — paste this into Higgsfield:
{the same shape — the one change from thumbnail 1}

3
The words on it:    {…}
Your expression:    {…}
The backdrop — paste this into Higgsfield:
{the same shape — the one change from thumbnail 1}

{only where the member's brokerage rules ask for it: "Your brokerage's mark, never another brokerage's · say it is an AI-made picture if your brokerage's rules ask you to"}
When they're made: drop the finished thumbnails into this video's folder (Content → Long-Form → {video}) and say "my thumbnail is done".
```
**Writing each backdrop** — one paragraph the member pastes as it is, in plain words, no jargon: the person is "the
person in the uploaded photo" (their real face, never altered into someone else); the expression the direction
needs; their place in the frame; the background and ONE supporting element at most (a guest beside them for an
interview — the guest's own photo uploaded too, with consent); the Final kit's highest-contrast pairing named in
plain words ("deep navy background, warm yellow accent") with the hex in brackets; the frame — "16:9, 1280×720";
"leave clear space on the [side] for text"; "no text in the image" — the member adds the words. Never another
brokerage's mark, never "#1 / best" words, never a compensation number, never a face that is not theirs. The
compliance part of the rules line is written in plain words — *"say it is an AI-made picture if your brokerage's
rules ask you to"* — never the phrase "AI-picture line". Nothing else in PART 3 — no scores, no why, no swipe-file
note, no backstory.
**The hand-off line to the member, in these words (said by the run that owns the close):** *"Your three thumbnails
are in your video's package — make thumbnail 1 first, in Higgsfield: upload your photo, paste the backdrop, add the
words. Drop the finished thumbnail into this video's folder and say 'my thumbnail is done'."* The expression to shoot
is the line to say before filming.

## Step 4b — "My thumbnail is done"
The member says it once the finished thumbnails are in the video's folder. **Which video:** the one this chat is
making; in a fresh chat, the video whose card or content-log row is at `Scripted` or later with no thumbnail
noted — say which in one line; "your turn" only when two videos fit. Look in that video's folder for the image
files. **Found** → note them on the card's 🖼 THUMBNAIL section, one line under the directions, replaced in place,
never stacked: `Thumbnail made: [the file name(s)] · [the date, in words]` (the card found by System ID → exact
title → near match; the board line read from `identity/publishing.md → Content board:`, then `identity/channel.md →
Board:`; no board → nothing to write). Then the win line, no question: *"✓ You made your thumbnail — it's with
this video."* — and, only when three thumbnail files are in the folder, one more sentence: *"When you publish,
upload all three if YouTube Studio shows 'Test & compare' — YouTube picks the winner."*
**Not found** → one line, and nothing more is asked — the member is never sent round again: *"I don't see it in
this video's folder yet. That's fine — keep it on your computer; you upload it at step 3 on publish day."*
Nothing else is written; no Brain file changes.

## Step 5 — After a month (when asked, or from `yt-analytics`)
How many people click, read from the member's own numbers after 30 days, under Mike's 6–10% band (his lesson
`97` — the band is his rule of thumb, said as his, never as a promise) → a spare title and three new directions,
written into the package's PART 3 in place; note which directions keep winning so the style settles. `yt-analytics`
reads the numbers; this skill only writes the next directions. To the member: "how many people click", never "CTR".

## Compliance (3-state — never a stop, never a detour)
Read `identity/compliance.md`'s first line, `Status:` — **`unset`** → PART 3 is still written, delivered and
saved under the package's stamp "hold until your compliance basics are set", and ONE line is said at the close:
*"One thing before this thumbnail goes on a video: say 'paste my compliance link' — two minutes — so your
brokerage's wording is on it."* (inside `yt-script`, `yt-make-video` or the Monday Kickoff, that run says its own
one line and this skill stays silent) · **`set`** → apply, remind once at the close: *"One thing: check this wording
with your brokerage, then say 'confirm my compliance'."* (silent inside those runs) · **`confirmed`** → apply.
Applied in every state: no "#1 / best" words, no other brokerage's logo, no compensation numbers in the words, the
brokerage name only as the file requires, the AI-likeness line where the file or the platform asks for one.

## Rules
- This skill makes no image and calls no image tool: it writes the directions — the words, the expression and the
  photo, the backdrop — and the member makes the thumbnail in Higgsfield.
- Never invent a headshot the member does not have; if the needed expression is missing, say which to shoot.
- Nothing is asked before the directions are written, and no score, criterion or bucket word ever reaches the
  member.
- The directions go to Higgsfield and nowhere else; the member-facing line never names another tool.
- Plain language: "your thumbnail brief", never the skill or file names in front of the member.
