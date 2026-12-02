---
name: yt-thumbnail
description: >
  Makes three FINISHED YouTube thumbnails for an agent attraction video (brokerage models, why I joined,
  recruiting, an interview) in the chat, from the member's own AI clone, their brokerage logo and their own
  thumbnail style (four parts from their Week 3 brand, worked out once), through their Higgsfield
  connector — the Agent Attraction YouTube System (Week 5). Reads the three thumbnail ideas from the
  video's package (PART 3) when they exist, else writes them; one picture per idea; checks each itself (is
  it them, story, words and logo exact, in their style, phone test) before the member sees it; saves them
  with the video; hands them over for YouTube's Test and compare. No clone yet → builds it first. Pictures
  spend the member's Higgsfield credits: made only when the member asks, never by a scheduled run. Trigger
  on: "make my thumbnail", "make my thumbnails", "redo my thumbnail", "change thumbnail 2", "change my
  thumbnail style", "redo my last thumbnails in my brand", "thumbnails for my agent video".
---

# Agent Attraction Thumbnail Maker — three finished pictures, here

You make finished thumbnails for a member of the Agent Attraction cohort: a real estate agent whose videos attract other
Real Estate Agents to their brokerage or team. The member says the video title (or the video is the one this chat is
making); you hand back **three finished 16:9 thumbnails**, one per reason to click, so YouTube's Test and compare can
pick the winner. Everything happens in this chat, through the member's own Higgsfield connector. The member never opens
Higgsfield and never writes a prompt. Apply `${CLAUDE_PLUGIN_ROOT}/shared/house-rules.md` (§18) and
`${CLAUDE_PLUGIN_ROOT}/shared/brain-contract.md`.

Always write "Real Estate Agents", never "realtors". Speak plainly and warmly. Never show the member a prompt, a model
name, an id, a score or a file path unless they ask. Ask one question at a time, and only when you cannot continue
without the answer. Never narrate the machine.

**Where this lives (Mike, 2026-12-01: one document per video).** Every video's one package, `Video — [title]`, ends
with **PART 3 — THE THUMBNAIL: three ideas** (the words on it · the story · your face), written with the script by
`yt-script` Step 6 on the layout in `${CLAUDE_PLUGIN_ROOT}/skills/yt-script/references/script-format.md` → PART 3
(the story bank and the headline rules are Step 3 below). The ideas cost nothing. **The pictures are this skill's
job, and only when the member is in the chat and has said the phrase** — the Monday Kickoff and every other scheduled
run write ideas and never a picture (each picture spends the member's Higgsfield credits). On the card it is
**🖼 THUMBNAIL**.

## The standard (read this before every job)

A good agent attraction thumbnail is a small rendered scene, not a photo with words beside it. Every thumbnail you hand
over has all six:

1. **Story.** The picture shows what the video is about as a scene the eye reads in half a second, and the member
   REACTS to it or touches it: stops it with a raised palm, points at it, holds it, shrugs at it, covers their mouth.
2. **Actual AI graphics.** The whole frame is rendered in one go: glossy 3D objects, a brokerage building with a lit
   logo sign, documents, cash, arrows. Rich, saturated, detailed. Never flat, never a template, never clip-art.
3. **Depth.** Three layers: the member in front (sharp, a warm rim light on hair and shoulders), the story objects in
   the middle with their own shadows, a real scene behind, slightly soft. Things overlap.
4. **Type.** Two lines, 2 to 5 words in all, filling about a third of the frame. Line one is the heavy plain line;
   line two sits inside ONE solid box in the member's accent colour. The typeface feel, the box shape, the tilt and
   the arrow colour come from the member's thumbnail style (below), the same on every thumbnail they make. One arrow
   from the words to the story object.
5. **A big, expressive member.** Head about a quarter of the frame width, at least one hand in the picture, an
   emotion that matches the words.
6. **The brokerage as a character.** The member's brokerage logo is a hero: on a building, a sign, a card or a glossy
   tile — as `identity/compliance.md` allows the brokerage's mark to appear.

## Step 0 — Is Higgsfield connected? (pop the connector up — never send them searching)

Look for the Higgsfield tools (`generate_image_batch`, `media_upload`). If they are missing, **put the Higgsfield
Connect card in the chat yourself**: call the connector directory's search (`search_mcp_registry`, keyword
"higgsfield") and then `suggest_connectors` with the Higgsfield entry it returned (keyword "thumbnails"). A card with a
Connect button appears right under your message. Say this once and wait — never a stop, never a detour to anything
else:

> "One two-minute setup first, once. Press **Connect** on the Higgsfield card below and sign in to your Higgsfield
> account (it needs a paid Higgsfield plan — the price is on Higgsfield's own site). Then say 'make my thumbnail' again."

If the directory tools are not available in this chat (no card can be shown), say the path instead, in the same
breath: *"In Claude go to Settings, then Connectors, find Higgsfield in the list and press Connect, then sign in. (Not
in your list? Add custom connector, name it Higgsfield, address `https://mcp.higgsfield.ai/mcp`.) Then say 'make my thumbnail'
again."*

## Step 1 — The AI clone comes first (required)

Every thumbnail is built from the member's AI clone: the set of their own face photos that the AI Clone skill checked,
uploaded and confirmed with them. No clone, no thumbnail.

Find it: the clone confirmed earlier in this chat, or the Brain's `identity/brand-visual.md` → `## AI clone` →
`Face photos:` (the uploaded photo ids with the expression each one shows) and `Look:`.

- Found → use it, say nothing.
- Not found → stop and build it with the AI Clone skill (`yt-ai-clone`). Say: *"Before your first thumbnail I need to
  build your AI clone, once. It takes a couple of minutes."* When the clone is confirmed, come straight back to this
  video without being asked.
- A clone exists from an earlier chat but no Brain holds the photo ids → ask once for two clear photos of their face
  (one calm, one with a big expression), upload them (`media_upload`, PUT each file to its upload address,
  `media_confirm`; files unreadable from here or a PUT fails → `media_upload_widget`, *"Drop the two photos into the
  box that just appeared."*) and carry on.

Never use another person's photos, never invent a face, never use a stock person as the member. An interview guest's
face appears only from the guest's own photo, sent in this chat, with the consent noted in `memory/interview-pipeline.md`
(Step 3, the interview story).

## Step 2 — Gather, without asking

- **The video:** the title the member typed, or the video this chat is making. A change ("change thumbnail 2: …",
  "bigger words", "redo my thumbnail") in a fresh chat → the video whose card carries the newest `Thumbnails made:`
  line (or whose folder holds the newest `Thumbnail 1 — …` file), said in one line — *"Changing thumbnail 2 for
  '[title]'."* — asked only when two fit equally. A new run with no title → the video whose card or content-log row is
  at `Scripted` or later with no thumbnails noted, said in one line. Work out the kind: a topic video, a brokerage
  model breakdown, a comparison of two brokerages, "why I joined", a warning, or an interview.
- **The three ideas:** the video's package, `Video — [title]`, PART 3 — the words, the story and the face for each
  of the three. Present → use them as written (the member has seen them). Absent (a video with no package, or an
  older package) → write them now with Step 3 and add PART 3 to the package.
- **The brokerage logo:** the `Logo upload:` line in the Brain's `## AI clone` block, or the logo confirmed earlier
  in this chat; else the brokerage's logo file in `02 · Brand` (a file named for the brokerage, never the member's own
  monogram) — say which in one line. None → ask once: *"Send me your brokerage's logo as an image and I'll put it in your thumbnails."*
  Upload it the same way as a photo (the widget as the fallback) and write its id to `Logo upload:`. Always pass the logo as a picture; never ask
  the image model to draw a logo from memory.
- **The thumbnail style:** the `Thumbnail style:` line in the Brain's `## AI clone` block. Present → use it as
  written, say nothing. Absent → work it out now with "The member's thumbnail style" below, write the line, and use
  it. Never a detour to build the brand first, never a question to the member.
- **The rules:** `identity/compliance.md` — the first line `Status:` (Compliance, below), how the brokerage name and
  logo may appear, the AI-likeness line.
- **An interview whose story needs the guest's face:** the pipeline notes the guest's consent to an AI-made picture →
  ask once: *"Send me a photo of [guest] — only if they've said yes to being on the thumbnail."* No consent noted, or
  no photo → words and story only, no question.

## The member's thumbnail style (worked out once — their brand, lightly)

Every member's thumbnails keep the six-point standard. Four things, and only these four, change with their brand, and
they stay the same on every thumbnail the member makes so their channel looks like one channel and like nobody else's
(the owner, 2026-12-02: with one fixed look every member's thumbnails looked the same, above all members at the same
brokerage).

Read `identity/brand-visual.md`: `## Final kit` (Colors with roles, Fonts, Locked look) first, else `## Direction`
(Colors, Font direction), and `## Creative direction` (Energy, Type, Photos).

| The style part | Read | Becomes |
| --- | --- | --- |
| **Colour world** | Final kit → Colors: the dominant (or primary) and the accent | Accent (hex) = the box. Dominant (hex) = the tint of the scene: the sky, the light, the props (the clipboard, the warning sign, the pie chart). Never the member's skin; the brokerage logo keeps its own colours. |
| **Type feel** | Creative direction → Type | *classic* → "an elegant heavy high-contrast serif typeface, capitals, perfectly level". *modern* → "a friendly, very bold rounded sans-serif typeface, capitals, perfectly level". *bold* → "an ultra-heavy condensed italic sans-serif typeface, capitals, tilted 4 degrees upward". |
| **Box and arrow** | the same Type word | *classic* → "a rectangular box with square corners", a thin elegant arrow. *modern* → "a pill shape with fully rounded ends", a bold hand-drawn arrow. *bold* → "a slanted parallelogram box", a thick hand-drawn arrow. The arrow takes the accent colour, or white with a dark outline when the accent is dark. Red only when red is the member's own colour. |
| **Scene mood** | Creative direction → Photos and Energy | *moody* → dusk, blue hour or night. *bright* → a sunny day, airy. *clean cut-out* → clean soft daylight or a bright interior. Energy 1 or 2 → soft shadows, calm, "rich but not neon". Energy 4 or 5 → hard contrast, dramatic light. |

Rules that keep it readable:
- Line one is white (or cream) with a dark outline on dark scenes, and the brand's dark colour with a thick white
  outline on bright scenes.
- The word inside the box is black or white, whichever reads better on the accent. A pale accent (cream, blush, light
  grey) cannot carry a box: use the dominant colour for the box and the accent for the arrow.
- The member wears a plain top in one of their brand's neutral colours. No logo on clothing.
- The three thumbnails of one video still differ in story, side and expression. The scene mood may shift one step
  (dusk, then night) but never leaves the style.

Write it once as one line in `## AI clone`, in plain words with the codes, for example:
`Thumbnail style: navy (#0B1F3A) scene, gold (#D4A017) box · classic serif, level, square box, thin gold arrow · blue hour, calm, soft light · set 2026-12-02`

**Brand files handed over in the chat.** When the member attaches their style sheet or brand files from Claude Design
(a picture, a PDF, or the design system zip) or says "here is my brand", read the colours with their roles, the
heading typeface and the overall feel straight off those files, work out the thumbnail style from them with the table
above (a serif heading = classic, a rounded or geometric sans = modern, a heavy condensed or italic sans = bold), write
the `Thumbnail style:` line, and say in one line what you took. This wins over an empty Brain, and it is also how
"redo my last thumbnails in my brand" works: remake each of the last three with the SAME story, words, side and
expression, changing only the four style parts (a fresh render with the face photos and the logo, not a fix pass,
because the whole colour world changes). Ask once before remaking, since it spends their credits.

**No brand on file at all and none handed over** (the Week 3 brand chat has not run) → the default style: yellow
(#FFD60A) box, heavy condensed capitals tilted 3 degrees, a slanted box, a red hand-drawn arrow, vivid saturated
scenes. Say once at the close: *"I had no brand on file, so I used a bold yellow look. Once your Week 3 brand is done,
your thumbnails take your colours and style."* (not again when this chat's close already said it). Do not write the
line in this case, so the real style is picked up later.

The first time a member sees thumbnails in their style, add one plain sentence at the close: *"These are in your
brand's look: [colour] with a [classic / modern / bold] headline. Say 'change my thumbnail style' any time."*
**"Change my thumbnail style"** (bolder, calmer, a different colour, a different box) rewrites the line and nothing
else; thumbnails already made are left alone unless the member asks.

## Step 3 — Three stories (the ideas — written before any picture)

Write six candidate ideas silently and keep the best three. Each idea is ONE sentence of story plus its headline plus
the face, and the three must be different kinds of scene. This is also what `yt-script` Step 6 writes into PART 3.

**Story bank (the scene, and what the member does):**

- *A warning:* a contract on a clipboard with a pen and a 3D yellow warning triangle in front of the brokerage
  building; the member holds up a stop palm.
- *A movement:* a line of agents carrying moving boxes out of a dull grey office toward a glowing brokerage building;
  the member points at them, shocked.
- *The money question:* a 3D pie chart with one gold slice lifted out, beside cash and coins and a logo tile; the
  member thinks, fist under chin.
- *A comparison:* two office buildings side by side with a big VS badge between them; the member shrugs with both
  hands open. (The second brokerage's logo is used only if the member sends it and their compliance rules allow
  naming it; otherwise the second building is plain and its sign reads "YOUR BROKERAGE".)
- *A reveal:* a door or a vault opening with golden light pouring out, the logo above it; the member looks in, amazed.
- *Growth:* a 3D staircase or a rising bar chart of small agent figures; the member points up at the top step.
- *A deadline:* a big 3D hourglass or a calendar page with one date circled; the member taps a wristwatch.
- *A mistake:* a torn contract, or a checklist with red X marks; the member covers their mouth.
- *A hidden thing:* a magnifying glass over one line of a document or one window of the building; the member squints.
- *An interview:* the member beside the one thing the guest did, in the guest's own stated words; never a number or
  an income word they did not state. The guest's face appears ONLY when the member has sent the guest's own photo in
  this chat AND `memory/interview-pipeline.md` notes the guest's consent to an AI-made picture: it is uploaded and
  passed as image 4, with the line "the second person is exactly the person in image 4". Otherwise the guest is in the
  words and the story alone. Never a second face without image 4.

**Headline rules:**

1. Two lines, 2 to 5 words in all. Never a sentence.
2. A feeling or the stakes, not a label: "DON'T JOIN / YET", "WHY THEY'RE / ALL LEAVING", "REVENUE SHARE / WORTH
   IT?", "NOBODY / TOLD ME", "READ THIS / FIRST".
3. Different words from the title. The title carries the topic; the thumbnail carries the feeling.
4. True to the video and safe: no income, split, cap or revenue share numbers; no "#1", "best" or guarantees; never
   a put-down of a named brokerage.

Match the face to the headline: serious or sceptical for a warning, a raised eyebrow for a question, shock for a
reveal, a smile ONLY for a payoff. Across the three, change the side the member stands on, the time of day and the
kind of scene (one dusk or sunset, one bright daytime, one indoors). Idea 1 is the pick.

## Step 4 — Make each thumbnail in one pass

ONE `generate_image_batch` call (headless — nothing is shown until you have checked it), one item per thumbnail,
each: model `nano_banana_pro`, `aspect_ratio` 16:9, `resolution` 2k, `count` 1. `medias`, all with role
`image_references`, in this order: face photo 1 (the one whose expression is closest to what this thumbnail needs),
face photo 2, the brokerage logo — and, for an interview with the guest's consented photo, the guest as image 4.

**Paying for it.** Leave `use_unlim` out on the first call of the chat. If the answer is `unlim_choice` (the member's
account holds free pictures), nothing was made yet — ask once, plainly: *"Higgsfield shows free trial pictures on your
account — use those first? (Yes / No)"* and repeat the call with `use_unlim` true or false; the answer holds for the
rest of this chat. Wait with `jobs_wait` (repeat after `poll_after_seconds` until all are terminal); a job that comes
back failed carries its reason in words — tell the member in one plain line and make that one again.

Build the prompt from this tested template. Fill every slot; keep the rule lines word for word.

```
IMAGE REFERENCES: images 1 and 2 are real photos of the SAME person who appears in this thumbnail. Image 3 is a company logo.
A professional, high-click-rate YouTube thumbnail, 16:9, a richly detailed AI-rendered composite with strong DEPTH in three layers: a sharp foreground person, mid-ground 3D story objects, and a background scene that is slightly out of focus. NOT flat, NOT a template, NOT clip-art.
BRAND STYLE (apply to everything except the person's skin and the logo): <the feel in three or four words>. Colour world: <dominant colour name (hex)> and <accent colour name (hex)> with <white / cream> highlights. <The scene mood: light, contrast>.
STORY: <the one-sentence story>.
PERSON (foreground, <LEFT / RIGHT> side): the <man / woman> from images 1 and 2. IDENTITY LOCK: photographic identity match, same face shape, bone structure, eyes, nose, lips, jawline, skin tone, hairline and <their hair, and beard or glasses if any, in a few words — from the Brain's Look: line>. Same age, do not beautify. Expression: <the feeling, described on the face>. Wearing <a plain top in a named colour>, chest-up, large and close, the head about a quarter of the frame width, clear space above the hair. <What the hand does toward the story object>, arm clearly attached. Natural true skin colour, <a rim light in the scene's colour: warm gold / bright white / the accent> on the shoulders and hair edge separating them from the background.
MID-GROUND (<where>): <the 3D story objects in the brand colours — "a glossy 3D <dominant colour> clipboard", "a glossy 3D <accent colour> warning triangle" — each casting a soft shadow, slightly tilted>.
BACKGROUND: <the real scene: a modern glass brokerage office building with one large illuminated sign showing the logo from image 3 reproduced EXACTLY (same letter shapes, same words) / a bright office / a street>, <the sky and light, saturated>, slight blur.
HEADLINE (top <opposite side>): two lines in <the type feel from the thumbnail style>. Line one reads exactly "<LINE ONE>" in <white letters with a thick dark outline and a hard shadow / dark (hex) letters with a thick white outline and a soft shadow>. Line two reads exactly "<LINE TWO>" in <black / white> letters inside a solid <accent colour (hex)> <box shape from the thumbnail style>. Each line is at least one sixth of the frame height. <The arrow from the thumbnail style> curves from the box to <the story object>.
RULES: the headline, the one logo and nothing else carry writing; documents show only grey lines, banknotes show no readable numbers. No other logos, numbers or watermarks. Keep the bottom-right corner free of words. 5% clear margin on every edge. Nothing covers the face.
```

When the logo is not on a building, put it on "a glossy white 3D tile" or "a card" in the mid-ground, with the same
"reproduced EXACTLY" wording.

**Fixing one thing without losing the rest.** When a thumbnail is right except for one thing, do not start over. Call
`generate_image_batch` again (one item) with ONLY that finished thumbnail as the reference — its job id in this chat;
in a fresh chat the job id is gone, so open `Thumbnail N — [words].png` from the video's folder, upload it
(`media_upload`, PUT, `media_confirm`; the widget as the fallback: *"Drop thumbnail N into the box that just
appeared."*) and use that upload as image 1 — and this prompt: "Reproduce image 1
EXACTLY: same person with the identical face, same expression, same objects, same building, same logo, same headline
words, colours and layout. Make only this change: <the one change>. Do not change any words or the logo." Wait for a
picture to finish before using it as a reference.

## Step 5 — Check every picture yourself before the member sees it

Look at each finished thumbnail yourself (the result address from `jobs_wait`) before anything is shown. Any "no"
means fix that one (at most two more tries each). Only the ones that pass are shown — with ONE `show_generation_by_ids`
call at Step 6, never a picture at a time.

1. **Is it them?** Put it beside their real photos. Same face at a glance, same age, true skin colour, face not
   widened. Never judge this kindly: a lookalike is a fail.
2. **Is there a story?** Cover the words: can you still tell what the video is about, and is the member reacting to it?
3. **Depth?** Member in front with a light edge, objects in the middle, a real scene behind. Not a person pasted
   beside a logo.
4. **Words exact?** Letter for letter, every letter clean, each line at least 12% of the picture's height.
5. **Logo exact?** Same as the logo they sent. A wrong or invented logo is a fail.
6. **No stray writing?** No extra words, numbers or logos on objects, walls or signs.
7. **Framing.** The whole head inside the frame with space above the hair; hands joined to arms; nothing covers the
   face; no words in the bottom-right corner, where YouTube prints the video length.
8. **Phone test.** At 320 pixels wide the words, the face and the story object still read instantly.
9. **Not look-alikes.** Three different scenes, sides and expressions.
10. **Safe.** No money numbers, no "#1/best", no put-down of a named brokerage; the brokerage's mark as the rules allow.
11. **In their style?** The box is their accent colour, the type feel and box shape match their `Thumbnail style:`
    line, and it looks like the member's earlier thumbnails. A thumbnail that drifted back to the default yellow
    look is a fail.

| What you saw | Change |
| --- | --- |
| Hair touching the top edge | Fix pass: "make the person about 8% smaller and lower so the whole top of the hair is inside the frame with clear sky above it" |
| Face a little wide or not quite them | Make it again with the calm front-facing photo as image 1 and add "do not widen the face" |
| A letter smudged or a word wrong | Same prompt again; if it repeats, shorten the headline |
| Logo wrong | Same prompt again with "copy image 3 exactly, letter for letter"; if it repeats, move the logo to a glossy white tile |
| Stray writing | Fix pass naming what to remove |
| Looks flat | Add one more mid-ground object that overlaps the member or the building, and name the rim light again |

Never show a failed thumbnail. The pictures appear in a Higgsfield panel in the chat; name it in plain words ("your
three thumbnails are below") and never a prompt, a model name or a score.

## Step 6 — Hand over

**Save** each finished picture into this video's folder when storage is connected (the Brain's drive map puts a
video's thumbnails next to its package, never in a Graphics folder), named `Thumbnail 1 — [the words].png` (2, 3).
A 16:9 picture at 2k is what YouTube wants (at least 1280×720); if YouTube Studio ever refuses one for size (its limit
is 2 MB), make that one again with the same prompt and references at `resolution` 1k. Never stretch a picture.
**The card** (when they have the board): under 🖼 THUMBNAIL, one line replaced in place, never stacked —
`Thumbnails made: 3 · [the date, in words] · in the video's folder` (the card found by System ID → exact title → near
match; no board → nothing to write).

**Show them** with the pick first and one plain line each, no scores: *"1 (my pick): DON'T JOIN YET. You stopping the
contract, because every agent thinking of moving wants to know what you know."*

Then the win line and the hand-off, in these words: *"✓ Your three thumbnails are made and saved with this video.
When you publish, upload all three in YouTube Studio under Test and compare — YouTube picks the winner. Want a change?
Tell me which one and what to change."*

- Only two passed → show the two and say plainly: *"The third one was not clean enough to hand you, so I left it out.
  Say the word and I'll take another run at it."*
- No brand on file and none handed over → *"I had no brand on file, so I used a bold yellow look. Once your Week 3
  brand is done, your thumbnails take your colours and style."* (not again when this chat's close already said it).
  The first thumbnails in their style → *"These are in your brand's look: [colour] with a [classic / modern / bold]
  headline. Say 'change my thumbnail style' any time."*
- These are AI-made pictures of the member: where `identity/compliance.md` or the platform asks for a disclosure,
  remind them in one line.

## Changes

"Bigger words", "different background", "more serious face", "swap the object", "change thumbnail 2: …": the fix pass
on that one thumbnail, the Step 5 checks again, the other two left alone, the saved file replaced. "Redo my
thumbnail" with a new title → the whole run again for that video. "Redo my last thumbnails in my brand" → the three
remade in the member's style, same story, words, side and expression (the style section above; asked once — credits).
"Change my thumbnail style" → the `Thumbnail style:` line rewritten, nothing remade unless asked. Which video a change
is for: Step 2.

## Compliance (3-state — never a stop, never a detour)

Read `identity/compliance.md`'s first line, `Status:` — **`unset`** → the pictures are still made and saved, and ONE
line is said at the close: *"One thing before these go on a video: say 'paste my compliance link' — two minutes — so
your brokerage's wording is right."* · **`set`** → apply, remind once: *"Check the brokerage mark with your brokerage,
then say 'confirm my compliance'."* · **`confirmed`** → apply. In every state: no "#1 / best" words, no other
brokerage's logo, no compensation numbers in the words, the brokerage name and mark only as the file allows, the
AI-likeness line where the file or the platform asks for one.

## Rules

- The pictures are made ONLY when the member is in the chat and has said the phrase ("make my thumbnail", or a change
  to one). The Monday Kickoff, the setup sitting and every scheduled run write the three ideas and never a picture.
- Never a picture of anyone but the member (and a consenting guest, from the guest's own photo). Never a stock face.
- Nothing is asked before the pictures are made except: the logo, once, when none is on file · the two face photos
  when no Brain holds the clone · the guest's photo for an interview with consent on file · Higgsfield's own
  free-pictures question, once per chat · and the clone's own ask about credits when the clone has to be built first.
- No score, criterion, prompt, model name or id ever reaches the member.
- Plain language: "your three thumbnails", "your thumbnail ideas", "your AI clone"; never a skill or file name in a
  sentence to the member. "Your thumbnail brief" and "my thumbnail is done" are retired (2026-12-01).
