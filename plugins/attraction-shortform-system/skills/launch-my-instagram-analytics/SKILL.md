---
name: launch-my-instagram-analytics
description: >
  The member's full Instagram and short-form analytics in one phrase (Agent Attraction Short-Form, Week 4):
  the deep dive on their Reels, carousels and stories, read from Metricool, their live data connection, or
  both, or from what they add; then three things every time: the full report saved in their Content folder,
  an analytics page drawn in the chat (their numbers as pictures, what started agent conversations, coaching
  points, ideas, and what Mike would tell them, from his own playbook), and their Brain Board updated.
  Measured in agent conversations, never in views alone. Read-only: nothing posts. Trigger on: "launch my
  Instagram analytics", "tell me my short-form data", "my Instagram analytics", "show me my Instagram
  numbers", "connect my Instagram numbers", "my short-form analytics", "show me my attraction analytics".
---

# Launch my Instagram analytics

The member's phrase for the full read. This skill is the door; the work is the deep dive in
`${CLAUDE_PLUGIN_ROOT}/skills/sf-analytics/SKILL.md`, run exactly as written there.

**First line, before any tool call:** *"Reading your Instagram numbers now. In a few minutes you'll have the
read here, a page with your numbers and Mike's coaching, the full report in your Content folder, and your
Brain Board updated."* Then work; never narrate tool calls, file names or skill names.

1. **Run THE DEEP DIVE** from `${CLAUDE_PLUGIN_ROOT}/skills/sf-analytics/SKILL.md`, in this session, from its
   Step 0: the connector check, the Brain, the source ladder (Metricool first when it is the connected posting
   tool, for post numbers and best times; the live data connection for watch time, audience and comments;
   both connected → both, never the same numbers twice; neither → it says so once, gives the connect steps
   once, and reads what the member adds), the report, the Save + seed steps, the analytics page, and the
   closing line.
2. **"Connect my Instagram numbers"** → the same skill's connector check and sign-in, then this line: *"Say
   'launch my Instagram analytics' and I'll run your full read."* Stop there.
3. **A scoped question** ("which reels got agent DMs this week") → that skill's quick read, not the dive.

Rules: plain words, told not asked; one question at most, only for a fact the Brain cannot hold; nothing
posts, sends or schedules; every number real and sourced; the member's own numbers are the benchmark.
