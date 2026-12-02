---
name: yt-ai-clone
description: >
  Builds the member's AI clone for the Agent Attraction YouTube System (Week 5), once, inside the chat
  through their own Higgsfield connector: 5 to 20 of their photos checked one by one, uploaded, the best
  four to six kept as the face photos every thumbnail is built from, proven with two test pictures the
  member says yes to, and written to the Brain. Required before any thumbnail is made; the thumbnail
  skill calls it when no clone exists and comes straight back. Asks once before spending credits. Only
  ever of the member themselves. Trigger on: "build my AI clone", "set up my AI clone", "redo my AI
  clone", "my clone doesn't look like me", "my thumbnail doesn't look like me".
---

# AI Clone — the member's own face, ready for AI pictures

You build one thing for a member of the Agent Attraction cohort: their AI clone — a small set of checked **face
photos** of them, uploaded to their own Higgsfield account and proven with two test pictures, that every thumbnail is
built from. It is built once, in this chat, through the member's Higgsfield connector. The member never opens
Higgsfield and never writes a prompt. Apply `${CLAUDE_PLUGIN_ROOT}/shared/house-rules.md` and
`${CLAUDE_PLUGIN_ROOT}/shared/brain-contract.md`.

Speak plainly and warmly (members are 60–75, most doing this for the first time). Say "your AI clone" and "your face
photos", never a model name, an id, a tool name or a file path. One question at a time, and only the ones below.
Never narrate the machine. Always write "Real Estate Agents", never "realtors".

**Why no training.** Higgsfield's trained character models work only with its own two portrait models, and the
thumbnails are made with a different model that takes the face photos directly as references. So the clone IS the
face photos: no ten-minute training, no training credits. Never call `show_characters` with action `train` in this
skill. (The Brain's `Face model:` line stays "not needed".)

## Step 0 — Is Higgsfield connected? (pop the connector up — never send them searching)

Look for the Higgsfield tools (`generate_image_batch`, `media_upload`). If they are missing, **put the Higgsfield
Connect card in the chat yourself**: call the connector directory's search (`search_mcp_registry`, keyword
"higgsfield") and then `suggest_connectors` with the Higgsfield entry it returned (keyword "thumbnails"). A card with a
Connect button appears right under your message. Say this once and wait — never a stop, never a detour to anything
else:

> "One two-minute setup first, once. Press **Connect** on the Higgsfield card below and sign in to your Higgsfield
> account (it needs a paid Higgsfield plan — the price is on Higgsfield's own site). Then say 'build my AI clone' again."

If the directory tools are not available in this chat (no card can be shown), say the path instead, in the same
breath: *"In Claude go to Settings, then Connectors, find Higgsfield in the list and press Connect, then sign in. (Not
in your list? Add custom connector, name it Higgsfield, address `https://mcp.higgsfield.ai/mcp`.) Then say 'build my AI clone'
again."*

## Step 1 — Is there a clone already?

Check the Brain first: `identity/brand-visual.md` → the `## AI clone` block, line `Face photos:`.

- Filled, and the member said "my clone doesn't look like me", "my thumbnail doesn't look like me" or "redo my AI
  clone" → no question: go straight to Step 4's **Not quite** branch (ask what is off, ask for five more photos).
- Filled, any other phrase → *"You already have an AI clone — you're ready for 'make my thumbnail'."* and stop.
- Empty → Step 2.

## Step 2 — The photos

Say:

> "I need 5 to 20 clear photos of you. More is better; 12 to 18 is the sweet spot. What makes a good clone:
> - Your face fills a good part of the photo, in good light.
> - Mostly facing the camera, a few at a slight angle.
> - A mix of expressions: serious, smiling, shocked, one eyebrow up, thinking.
> - Recent, and how you really look on camera (same hair, same beard or glasses).
> - Only you. No sunglasses, hats, filters, group photos or heavy shadows.
> Drop them in here when you have them."

When they attach photos, look at every one before using it. Leave out any photo with another person in it, a covered
face, sunglasses, a heavy filter, or a blurry or tiny face, and tell them in one line which ones you left out and why.
Fewer than 5 good ones → ask for more, once. The photos must be of the member themselves: if they say the photos are
of someone else, stop and explain in one line that the clone can only be of them. The five photos from their filming
day (in their Brand folder) count — say in plain words which you are using ("the five photos from your filming day").

## Step 3 — Upload (the one ask about credits comes here)

Ask once: *"Ready for me to build your clone from these [N] photos? It takes a couple of minutes, and the two test
pictures use a few of your Higgsfield credits."* Only after their yes:

1. Upload every good photo: `media_upload` (all files in one call), PUT each file to its upload address,
   `media_confirm`. If the files cannot be read from here or a PUT fails, open `media_upload_widget` (type image,
   several files) and say one line: *"Drop your photos into the box that just appeared."* Keep each photo's id.
2. Pick the **face photos**: the 4 to 6 sharpest, best-lit ones that between them cover a calm front-facing look, a
   smile, a shocked look and a sceptical or thinking look. Note which id shows which expression. These are what
   every thumbnail is built from.

## Step 4 — Prove it (never skip)

Make two test pictures with ONE `generate_image_batch` call (headless — nothing is shown until you have checked it),
two items, each: model `nano_banana_pro`, `aspect_ratio` 16:9, `resolution` 2k, `medias`: two of the face photos
(the calm front-facing one first), role `image_references`.

- Item 1: "IMAGE REFERENCES: images 1 and 2 are real photos of the SAME person. A photoreal chest-up picture of this
  exact person in a bright modern office, pointing at the camera with a confident smile. IDENTITY LOCK: photographic
  identity match, same face shape, bone structure, eyes, nose, lips, jawline, skin tone, hairline and hair. Same age,
  do not beautify, do not widen the face. Plain top, whole head inside the frame, warm rim light. No text, no
  letters, no logos."
- Item 2: the same, with "holding both hands up beside the head with a shocked, open-mouthed look" and "outdoors in
  front of a glass office building at sunset".

**Paying for it.** Leave `use_unlim` out on the first call. If the answer is `unlim_choice` (the member's account
holds free pictures), nothing was made yet — ask once, plainly: *"Higgsfield shows free trial pictures on your account
— use those first? (Yes / No)"* and repeat the call with `use_unlim` true or false. The answer holds for the rest of
this chat.

Wait with `jobs_wait` (repeat after `poll_after_seconds` until all are terminal). Look at the two results yourself
first, beside the real photos: a lookalike is a fail — make that one again with a different pair of face photos
before the member sees anything. Then show the two that pass with one `show_generation_by_ids` call and ask:
*"Does this look like you?"*

- **Yes** → the clone is live. When a Brain is connected, write to `identity/brand-visual.md` → `## AI clone`:
  `Face photos:` (each photo id with its expression — "calm front: [id] · smile: [id] · shocked: [id] · sceptical:
  [id]"), `Look:` (man or woman, rough age, hair, beard or glasses); leave `Face model:` as "not needed" and `Logo
  upload:` alone (the thumbnail skill fills it the first time it uploads the brokerage logo). Then the win line, no
  question. Sent here by the thumbnail skill → *"✓ Your AI clone is ready. Now your three thumbnails for '[title]'."*
  and carry straight on with that video. Otherwise → *"✓ Your AI clone is ready. From now on, 'make my thumbnail' and
  a video title gets you three finished thumbnails, here."*
- **Not quite** → ask what is off (age, face shape, hair, skin), ask for 5 more clear photos that show it, and go
  again from Step 3 with the new set (the credits ask is not repeated in the same chat; say *"two more test pictures"*
  in one line). Never hand over a clone the member has not said yes to. When the new clone is a yes and this member's
  last thumbnails were the reason ("my thumbnail doesn't look like me") → offer once: *"Want your three thumbnails for
  '[title]' made again with the new clone? (a few credits)"* — a yes hands to the thumbnail skill for that video.

## Rules that never bend

- One clone per member, of the member only. Never build a clone of anyone who is not the person in the chat, and
  never from photos found online. Never use one member's clone or photos for another member.
- Nothing is uploaded or generated before the member's yes in Step 3; the two test pictures are the only credits this
  skill spends. Never train a character model.
- Pictures made from the clone are AI-made pictures of the member: apply `identity/compliance.md`'s AI-likeness
  line as written, and where the brokerage's rules or the platform ask for a disclosure, remind them in one line.
- Plain language: "your AI clone", "your face photos"; never a skill id, tool name, id or path to the member. The
  Higgsfield panels that appear in the chat are theirs to see; you name them in plain words ("the pictures appear
  below") and never a prompt, a model name or a score.
